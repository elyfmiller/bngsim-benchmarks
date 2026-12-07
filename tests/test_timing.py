"""The interleaved timing protocol, driven by a fake clock so every duration is
exact, and the per-engine absolute-time statistics."""

from __future__ import annotations

import numpy as np
import pytest

from bench.timing import absolute_time_stats, round_robin_interleaved


class FakeClock:
    """A clock that only moves when an engine 'runs'."""

    def __init__(self):
        self.now = 0.0
        self.log: list[str] = []

    def __call__(self):
        return self.now

    def engine(self, name, seconds):
        def run():
            self.log.append(name)
            self.now += seconds
            return name
        return run


def test_every_engine_is_measured_the_same_number_of_rounds():
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.engine("B", 3.0), "C": clk.engine("C", 5.0)},
        warmup_rounds=1, min_rounds=5, max_rounds=5, clock=clk)
    assert reps["rounds"] == 5
    assert reps["order"] == "A B C"
    for name, secs in (("A", 1.0), ("B", 3.0), ("C", 5.0)):
        assert reps["engines"][name]["seconds"] == [secs] * 5


def test_two_engine_median_ratio_is_exact():
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.engine("B", 3.0)},
        warmup_rounds=1, min_rounds=5, max_rounds=5, clock=clk)
    stats = absolute_time_stats({k: v["seconds"] for k, v in reps["engines"].items()})
    # No spread at all: each engine's median is its one duration, CI collapses to it.
    assert stats["A"]["median_seconds"] == pytest.approx(1.0, rel=1e-12)
    assert stats["B"]["median_seconds"] == pytest.approx(3.0, rel=1e-12)
    for name in ("A", "B"):
        assert stats[name]["ci_low"] == pytest.approx(stats[name]["median_seconds"], rel=1e-12)
        assert stats[name]["ci_high"] == pytest.approx(stats[name]["median_seconds"], rel=1e-12)


def test_engines_rotate_the_start_each_round_after_warmup():
    clk = FakeClock()
    round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.engine("B", 1.0), "C": clk.engine("C", 1.0)},
        warmup_rounds=1, min_rounds=3, max_rounds=3, clock=clk)
    # warm-up round starts at A (ABC), then measured rounds rotate the start:
    # round 0 ABC, round 1 BCA, round 2 CAB -- no engine is always first.
    assert "".join(clk.log) == "ABC" + "ABC" + "BCA" + "CAB"


def test_captures_one_output_per_kept_round_not_warmups():
    clk = FakeClock()
    a_seen: list[int] = []

    def a():
        a_seen.append(len(a_seen))
        clk.now += 1.0
        return ("a", len(a_seen))

    reps = round_robin_interleaved(
        {"A": a, "B": clk.engine("B", 1.0)},
        warmup_rounds=1, min_rounds=3, max_rounds=3, clock=clk,
        captures={"A": lambda v: v[1]})
    # One capture per kept round, aligned with the timings; the warm-up round (the
    # first call of each engine) is not captured.
    assert reps["engines"]["A"]["outputs"] == [2, 3, 4]
    assert len(reps["engines"]["A"]["outputs"]) == reps["rounds"]
    # An engine with no capture carries no outputs key.
    assert "outputs" not in reps["engines"]["B"]


def test_warmup_rounds_are_not_measured():
    clk = FakeClock()
    durations = iter([100.0, 1.0, 1.0, 1.0])  # the first A call is a slow cold start

    def a():
        clk.now += next(durations)

    reps = round_robin_interleaved(
        {"A": a, "B": clk.engine("B", 2.0)},
        warmup_rounds=1, min_rounds=3, max_rounds=3, clock=clk)
    assert reps["engines"]["A"]["seconds"] == [1.0, 1.0, 1.0]


def test_budget_stops_after_min_rounds_but_never_before():
    clk = FakeClock()
    # Each round costs 10 s; the 15 s budget is spent after 2 rounds, but 3 required.
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 5.0), "B": clk.engine("B", 5.0)},
        warmup_rounds=0, min_rounds=3, max_rounds=20, budget_seconds=15.0, clock=clk)
    assert reps["rounds"] == 3


def test_max_rounds_caps_a_cheap_job():
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1e-4), "B": clk.engine("B", 1e-4)},
        warmup_rounds=0, min_rounds=2, max_rounds=7, budget_seconds=1e9, clock=clk)
    assert reps["rounds"] == 7


def _noisy(seed=1, n=15, ratios=(1.0, 2.0)):
    rng = np.random.default_rng(seed)
    return {chr(ord("A") + i): (r * 0.010 * rng.lognormal(0.0, 0.1, n)).tolist()
            for i, r in enumerate(ratios)}


def test_interval_brackets_each_engine_median():
    stats = absolute_time_stats(_noisy())
    for name, s in stats.items():
        assert s["ci_low"] <= s["median_seconds"] <= s["ci_high"]
        assert s["ci_low"] < s["ci_high"]


def test_same_repetitions_give_the_same_interval():
    secs = _noisy()
    assert absolute_time_stats(secs) == absolute_time_stats(secs)


def test_scaling_time_scales_the_medians_and_bounds():
    secs = _noisy()
    s1 = absolute_time_stats(secs)
    s2 = absolute_time_stats({k: [x * 1000 for x in v] for k, v in secs.items()})
    for name in secs:
        for key in ("median_seconds", "ci_low", "ci_high"):
            assert s2[name][key] == pytest.approx(s1[name][key] * 1000, rel=1e-12)


@pytest.mark.parametrize("secs", [
    {},                                   # no engines
    {"A": [], "B": []},                   # no rounds
    {"A": [1.0, 2.0], "B": [1.0]},        # unequal round counts
    {"A": [0.0, 1.0], "B": [1.0, 1.0]},   # a non-positive time
])
def test_bad_repetitions_are_refused(secs):
    with pytest.raises(ValueError):
        absolute_time_stats(secs)


def test_no_engines_is_refused():
    with pytest.raises(ValueError):
        round_robin_interleaved({}, min_rounds=1, max_rounds=1)


def test_min_rounds_above_max_rounds_is_refused():
    with pytest.raises(ValueError):
        round_robin_interleaved({"A": lambda: None}, min_rounds=5, max_rounds=4)


# --- The sweeps' early stop: once every watched ratio's interval is tight -------------


class NoisyClock(FakeClock):
    """A fake clock whose engines take ``base * factor`` seconds, the factors drawn
    from a fixed sequence per engine."""

    def jittered(self, name, base, factors):
        it = iter(factors)

        def run():
            self.log.append(name)
            self.now += base * next(it)
        return run


def test_tight_ratio_stops_at_ci_min_rounds():
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.engine("B", 3.0)},
        warmup_rounds=1, min_rounds=5, max_rounds=20, budget_seconds=1e9, clock=clk,
        ratios=[["B", "A"]], ci_half_width=0.01, ci_min_rounds=3)
    # No spread: the interval of B/A collapses to 3 as soon as it may be read.
    assert reps["rounds"] == 3
    assert reps["stop"]["reason"] == "ci_half_width"
    assert reps["stop"]["ratios"]["B/A"]["ratio"] == pytest.approx(3.0)
    assert reps["stop"]["ratios"]["B/A"]["half_width"] == pytest.approx(0.0, abs=1e-12)
    assert all(len(e["seconds"]) == 3 for e in reps["engines"].values())


def test_ci_stop_never_before_ci_min_rounds():
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.engine("B", 1.0)},
        warmup_rounds=0, min_rounds=5, max_rounds=20, budget_seconds=1e9, clock=clk,
        ratios=[["B", "A"]], ci_half_width=0.5, ci_min_rounds=4)
    assert reps["rounds"] == 4


def test_ci_min_rounds_defaults_to_min_rounds():
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.engine("B", 2.0)},
        warmup_rounds=0, min_rounds=6, max_rounds=20, budget_seconds=1e9, clock=clk,
        ratios=[["B", "A"]], ci_half_width=0.01)
    assert reps["rounds"] == 6
    assert reps["stop"]["ci_min_rounds"] == 6


def test_a_wide_ratio_runs_to_the_old_rule_and_says_which():
    # B alternates 1x and 2x its time: the ratio's interval never gets within 1%, so the
    # budget rule stops it (5 rounds of 10 s each pass the 40 s budget), as without the
    # early stop.
    clk = NoisyClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 4.0), "B": clk.jittered("B", 4.0, [1, 2] * 20)},
        warmup_rounds=0, min_rounds=5, max_rounds=20, budget_seconds=40.0, clock=clk,
        ratios=[["B", "A"]], ci_half_width=0.01, ci_min_rounds=3)
    clk1 = FakeClock()
    plain = round_robin_interleaved(
        {"A": clk1.engine("A", 4.0), "B": clk1.engine("B", 6.0)},
        warmup_rounds=0, min_rounds=5, max_rounds=20, budget_seconds=40.0, clock=clk1)
    assert reps["rounds"] == 5 and reps["stop"]["reason"] == "budget"
    assert reps["stop"]["ratios"]["B/A"]["half_width"] > 0.01
    assert "stop" not in plain  # no early stop asked for: the record is as before
    clk2 = NoisyClock()
    capped = round_robin_interleaved(
        {"A": clk2.engine("A", 1e-3), "B": clk2.jittered("B", 1e-3, [1, 2] * 20)},
        warmup_rounds=0, min_rounds=5, max_rounds=8, budget_seconds=1e9, clock=clk2,
        ratios=[["B", "A"]], ci_half_width=0.01, ci_min_rounds=3)
    assert capped["rounds"] == 8 and capped["stop"]["reason"] == "max_rounds"


def test_every_watched_ratio_must_be_tight():
    # C/A is exact from the start; B/A is not: the run goes on past ci_min_rounds.
    clk = NoisyClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.jittered("B", 1.0, [1, 3] * 20),
         "C": clk.engine("C", 2.0)},
        warmup_rounds=0, min_rounds=5, max_rounds=12, budget_seconds=1e9, clock=clk,
        ratios=[["C", "A"], ["B", "A"]], ci_half_width=0.01, ci_min_rounds=3)
    assert reps["rounds"] == 12 and reps["stop"]["reason"] == "max_rounds"
    assert set(reps["stop"]["ratios"]) == {"C/A", "B/A"}
    # With only the exact ratio watched, it stops at once.
    clk = NoisyClock()
    reps = round_robin_interleaved(
        {"A": clk.engine("A", 1.0), "B": clk.jittered("B", 1.0, [1, 3] * 20),
         "C": clk.engine("C", 2.0)},
        warmup_rounds=0, min_rounds=5, max_rounds=12, budget_seconds=1e9, clock=clk,
        ratios=[["C", "A"]], ci_half_width=0.01, ci_min_rounds=3)
    assert reps["rounds"] == 3


def test_a_ratio_of_an_engine_not_timed_is_left_out():
    # The other engine failed to build, so only BNGsim is timed: no ratio is left, and
    # only the old rule stops the run.
    clk = FakeClock()
    reps = round_robin_interleaved(
        {"bngsim": clk.engine("bngsim", 1.0)},
        warmup_rounds=0, min_rounds=5, max_rounds=9, budget_seconds=1e9, clock=clk,
        ratios=[["roadrunner", "bngsim"]], ci_half_width=0.01, ci_min_rounds=3)
    assert reps["rounds"] == 9
    assert reps["stop"]["reason"] == "max_rounds" and reps["stop"]["ratios"] == {}


@pytest.mark.parametrize("kw", [{"ci_half_width": 0.0}, {"ci_half_width": -1.0},
                                {"ci_half_width": 0.01, "ci_min_rounds": 1},
                                {"ci_half_width": 0.01, "ci_min_rounds": 21}])
def test_bad_early_stop_is_refused(kw):
    with pytest.raises(ValueError):
        round_robin_interleaved({"A": lambda: None, "B": lambda: None}, min_rounds=5,
                                max_rounds=20, ratios=[["B", "A"]], **kw)


def test_ratio_interval_pairs_rounds_and_is_scale_free():
    from bench.timing import ratio_interval

    secs = _noisy(n=12)
    r = ratio_interval(secs["B"], secs["A"])
    assert r["ci_low"] <= r["ratio"] <= r["ci_high"]
    assert r["ratio"] == pytest.approx(np.median(secs["B"]) / np.median(secs["A"]))
    assert r["half_width"] == pytest.approx((r["ci_high"] - r["ci_low"]) / 2 / r["ratio"])
    s = ratio_interval([x * 7 for x in secs["B"]], [x * 7 for x in secs["A"]])
    assert s["half_width"] == pytest.approx(r["half_width"], rel=1e-12)
    assert ratio_interval(secs["B"], secs["A"]) == r  # fixed seed
    # A drift both engines shared in a round cancels: the same factor on both engines'
    # times in each round leaves a constant ratio, and an interval of zero width.
    drift = np.linspace(1.0, 3.0, 12)
    tight = ratio_interval((2.0 * drift).tolist(), drift.tolist())
    assert tight["ratio"] == pytest.approx(2.0) and tight["half_width"] == pytest.approx(0.0)
    with pytest.raises(ValueError):
        ratio_interval([1.0, 2.0], [1.0])
