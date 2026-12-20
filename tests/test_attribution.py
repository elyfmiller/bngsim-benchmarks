"""The reviewed attributions of published results (published/attributions.yaml)."""

from __future__ import annotations

import pytest
import yaml
from conftest import REPO

from bench import attribution as a

EVIDENCE = "https://example.org/note"


def _notes(**sections):
    return a.parse({"schema": 1, **sections})


def _diff(**kw):
    return {"suite": "ode-sbml", "problem": "winter", "setting": "auto", "engine": "roadrunner",
            "version": "2.11.0", "wrong": "reference", "reason": "steps over the stimulus",
            "evidence": EVIDENCE, **kw}


def _row(**kw):
    return {"suite": "ode-sbml", "problem": "winter", "setting": "auto", "engine": "roadrunner",
            "engine_version": "2.11.0", "status": "DIFF", "error": None, **kw}


def test_the_committed_file_is_valid_and_every_link_is_a_url():
    notes = a.load(REPO / "published")
    assert notes.diffs and notes.issues and notes.screening
    for d in notes.diffs:
        assert d.evidence.startswith("https://") and a.is_reference(d.engine)
    for s in notes.screening:
        assert s.kind in a.KINDS and s.model.startswith("https://")
        assert (s.issue == a.NOT_FILED or s.issue.startswith("https://")
                or s.issue.startswith(a.CHECK))


def test_a_diff_is_attributed_only_at_the_version_it_was_established_on():
    notes = _notes(diffs=[_diff()])
    row = a.annotate(notes, _row())
    assert (row["attributed_to"], row["attribution"], row["evidence"]) == (
        "reference", "steps over the stimulus", EVIDENCE)
    # Another libRoadRunner: the DIFF stands.
    assert "attributed_to" not in a.annotate(notes, _row(engine_version="2.12.0"))
    # Only a DIFF is attributed, and never a refuted one (it already failed).
    assert "attributed_to" not in a.annotate(notes, _row(status="ok"))
    assert "attributed_to" not in a.annotate(notes, _row(refuted_by="a b"))
    # COPASI's version is matched without the wrapper beside it.
    copasi = _notes(diffs=[_diff(engine="copasi", version="4.48.311")])
    assert a.annotate(copasi, _row(engine="copasi", engine_version="4.48.311 (BASICO 0.92)"))[
        "attributed_to"] == "reference"


@pytest.mark.parametrize("entry, message", [
    (_diff(wrong="bngsim"), "`wrong` must be one of"),
    (_diff(evidence="see the notes"), "evidence must be a URL"),
    (_diff(engine="bngsim_ssa"), "BNGsim's own"),
    (_diff(reason=""), "`reason` is required"),
])
def test_an_attribution_without_what_it_needs_is_refused(entry, message):
    with pytest.raises(a.AttributionError, match=message):
        _notes(diffs=[entry])


def test_an_unknown_section_or_schema_is_refused():
    with pytest.raises(a.AttributionError, match="unknown section"):
        a.parse({"schema": 1, "masks": []})
    with pytest.raises(a.AttributionError, match="schema"):
        a.parse({"schema": 2})
    assert a.parse(None) == a.Notes()


def test_issues_link_the_rows_they_explain():
    notes = _notes(issues=[
        {"url": "https://x/amici/1", "summary": "s", "about": "amici",
         "error": "has no attribute 'getValue'"},
        {"url": "https://x/bngsim/2", "summary": "s", "about": "bngsim",
         "problems": ["macken"], "settings": ["nf_reject"]}])
    crash = _row(engine="amici", status="crash",
                 error="AttributeError: 'Compartment' object has no attribute 'getValue'")
    assert a.annotate(notes, crash)["issue"] == "https://x/amici/1"
    assert a.annotate(notes, _row(engine="amici", status="crash", error="other"))["issue"] is None
    # An issue about BNGsim is linked from every row of the jobs it matches.
    nf = _row(suite="nf-xml-aggregation", problem="macken", setting="nf_reject", engine="nfsim")
    out = a.annotate(notes, nf)
    assert out["bngsim_issue"] == "https://x/bngsim/2" and out["issue"] is None
    assert a.annotate(notes, {**nf, "setting": "nf_exact"})["bngsim_issue"] is None


def test_a_failure_the_harness_caused_is_named_as_ours():
    notes = _notes(harness=[{"engine": "run_network", "problems": ["rohrs"],
                             "error": "edgepop: ", "reason": "no reply on stdin"}])
    row = _row(problem="rohrs", engine="run_network@nc=10", status="crash",
               error="RuntimeError: run_network failed (killed by signal 11): edgepop: CD3z()")
    assert a.annotate(notes, row)["attributed_to"] == "harness"
    assert "attributed_to" not in a.annotate(notes, {**row, "error": "CVODE error -4"})
    with pytest.raises(a.AttributionError, match="reference engine"):
        _notes(harness=[{"problems": ["rohrs"], "reason": "r"}])


def test_a_diff_the_harness_check_scored_wrongly_is_named_as_ours():
    # The steady state's engine-free checks are our code: an entry may name them, for
    # a DIFF they scored, at the BNGsim version (the row's engine_version) it was
    # established on. A row of BNGsim itself, or a check that passed, is not matched.
    notes = _notes(harness=[{"engine": "engine_free", "suites": ["ss-net"],
                             "problems": ["imoto"], "versions": ["0.19.0"],
                             "reason": "the reader missed the clamp"}])
    row = _row(suite="ss-net", problem="imoto", setting="newton", engine="engine_free",
               engine_version="0.19.0", status="DIFF")
    out = a.annotate(notes, row)
    assert (out["attributed_to"], out["attribution"]) == ("harness", "the reader missed the clamp")
    for other in ({"engine_version": "0.20.0"}, {"status": "ok"}, {"engine": "bngsim"},
                  {"problem": "gardner"}):
        assert "attributed_to" not in a.annotate(notes, {**row, **other})
    # Its rows are BNGsim's, so an entry names the BNGsim versions it holds for.
    with pytest.raises(a.AttributionError, match="BNGsim versions"):
        _notes(harness=[{"engine": "engine_free", "problems": ["imoto"], "reason": "r"}])
    # It names the check, not BNGsim's family: an entry for "bngsim" is refused.
    with pytest.raises(a.AttributionError, match="harness's own check"):
        _notes(harness=[{"engine": "bngsim", "problems": ["imoto"], "reason": "r"}])
    # A reference entry still matches by family, not by the check's name.
    ref = _notes(harness=[{"engine": "roadrunner", "problems": ["imoto"], "reason": "r"}])
    assert "attributed_to" not in a.annotate(ref, row)


def test_engines_are_grouped_by_the_engine_their_variants_belong_to():
    assert a.family("run_network@nc=10") == "run_network" == a.family("run_network_fd")
    assert a.family("fd_roadrunner") == "roadrunner"
    assert a.family("amici_newton") == "amici"
    assert a.family("amici_newton_only") == "amici"
    for own in ("bngsim", "bngsim_ssa", "bngsim@nc=30", "exact@nc=100", "engine_free"):
        assert a.family(own) == "bngsim" and not a.is_reference(own)
    rec = {"environment": {"bionetgen": {"version": "2.9.3"},
                           "copasi": {"version": "4.48.311", "basico": "0.92"}}}
    assert a.engine_version(rec, "run_network@nc=10") == "2.9.3"
    assert a.engine_version(rec, "copasi") == "4.48.311 (BASICO 0.92)"
    assert a.engine_version(rec, "amici") is None
    # The patched AMICI reports the release's version; its rows name it by its label,
    # and it never matches an attribution of the release.
    label = "1.2.0 + backported fixes (wshlavacek/AMICI v1.2.0-bench.2, f9f0dfe3)"
    patched = {"environment": {"amici": {"version": "1.2.0", "patched": True,
                                         "label": label}}}
    assert a.engine_version(patched, "amici") == label
    assert a._version_key(label) == "1.2.0 + backported fixes" != "1.2.0"
    assert a.engine_version({"environment": {"amici": {"version": "1.2.0", "label": None}}},
                            "amici") is None
    assert a.label("run_network", "2.9.3") == "run_network (BioNetGen 2.9.3)"


@pytest.mark.parametrize("row, kind, symptom", [
    (_row(engine="copasi", status="crash", error="KeyError: \"['EGF', 'I'] not in index\""),
     "missing output", "the time course BASICO's run_time_course returned has no column for "
     "EGF, I (KeyError: \"['EGF', 'I'] not in index\")"),
    (_row(engine="copasi", status="crash",
          error="RuntimeError: output is not at the protocol's times: 1001 times from 0 to 1000"),
     "missing output", "the time course returned is not at the requested times: 1001 times "
     "from 0 to 1000"),
    (_row(engine="amici", status="timeout", error="TIMEOUT: no result within the 3600 s budget"),
     "too slow", "no result within the 3600 s budget"),
    (_row(engine="copasi", status="crash", error="RuntimeError: COPASI steady state not found at point 0"),
     "did not converge", "COPASI steady state not found at point 0"),
    (_row(engine="amici", status="crash",
          error="RuntimeError: AMICI steady state failed at point 0 with status -99"),
     "did not converge", "AMICI steady state failed at point 0 with status -99"),
    (_row(engine="roadrunner", status="crash",
          error="RuntimeError: steadyState() failed: Jacobian matrix singular in NLEQ. "
                "Failed to converge to steady state."),
     "did not converge", "steadyState() failed: Jacobian matrix singular in NLEQ. "
     "Failed to converge to steady state."),
    (_row(engine="amici", status="crash",
          error="OFF_MANIFOLD: at point 0 a conservation law's total moved"),
     "wrong answer", "OFF_MANIFOLD: at point 0 a conservation law's total moved"),
    (_row(engine="nfsim", status="n/a", error="UNSUPPORTED: NFsim cannot replay it"),
     "unsupported", "NFsim cannot replay it"),
    (_row(engine="roadrunner", status="crash", error="OTHER_STATE: at point 7 it returned x"),
     "wrong answer", "OTHER_STATE: at point 7 it returned x"),
    (_row(engine="amici", status="crash", error="RuntimeError: AMICI simulation failed"),
     "crash", "AMICI simulation failed"),
    (_row(engine="amici", status="DIFF", refuted_by="roadrunner run_network",
          max_err_over_peak="5.2e+219"),
     "refuted", "disagrees with BNGsim (worst species off by 5.2e+219 of its peak); roadrunner, "
     "run_network agree with BNGsim and disagree with it"),
    (_row(status="DIFF", attributed_to="reference", attribution="steps over it"),
     "DIFF (attributed)", "steps over it"),
])
def test_a_reference_row_says_what_it_got_wrong_in_one_line(row, kind, symptom):
    assert (a.kind(row), a.symptom(row)) == (kind, symptom)


def test_non_default_modes_are_marked_apart():
    assert a.is_extra_mode({"engine": "amici_newton"})
    assert a.is_extra_mode({"engine": "amici_newton_only"})
    assert a.is_extra_mode({"engine": "amici_newton", "setting": "amici-direct"})
    assert not a.is_extra_mode({"engine": "amici_newton", "setting": "required"})
    assert not a.is_extra_mode({"engine": "amici"})
    assert not a.is_extra_mode({"engine": "run_network@nc=10"})


def test_the_kind_of_wrong_answer_is_named():
    assert a.subkind({"status": "crash", "error": "OFF_MANIFOLD: a conservation law moved"}) \
        == "off the conservation laws"
    assert a.subkind({"status": "crash", "error": "OTHER_STATE: an unstable steady state"}) \
        == "a different steady state"
    assert a.subkind({"status": "crash", "error": "NOT_A_STEADY_STATE: net rate"}) \
        == "not a steady state"
    assert a.subkind({"status": "DIFF", "attributed_to": "reference",
                      "attribution": "steps over the event's discontinuity"}) \
        == "event semantics"


def test_a_row_that_got_nothing_wrong_has_no_kind():
    assert a.kind(_row(status="ok")) is None
    assert a.kind(_row(status="not_applicable")) is None
    # A DIFF nobody attributed is a disagreement of BNGsim's, not a reference failure.
    assert a.kind(_row(status="DIFF")) is None
    assert a.kind(_row(status="DIFF", attributed_to="convention")) is None


def test_the_committed_issues_match_what_they_name():
    data = yaml.safe_load((REPO / "published" / a.FILE).read_text())
    assert {i["about"] for i in data["issues"]} <= {"bngsim", "amici", "copasi", "run_network",
                                                    "nfsim", "roadrunner", "rulemonkey"}


# --------------------------------------------------------------------------- #
# An attribution that is a job's only evidence holds for the BNGsim it was
# established on (sole_evidence), as ssa-sbml #9 (Proctor 2007) is: both references
# that run there are blamed, and run_network does not apply.
# --------------------------------------------------------------------------- #
PROCTOR2007 = "telomere_uncapping_checkpoint_proctor2007"
PROCTOR2017 = "mirna_positive_feedback_osteoarthritis_proctor2017"


def _job_rows(problem, statuses, bngsim_version):
    base = {"suite": "ssa-sbml", "position": 9, "problem": problem, "setting": "auto",
            "outcome": "DIFF", "bngsim_version": bngsim_version}
    versions = {"run_network": "2.9.5", "roadrunner": "2.11.0",
                "copasi": "4.49.312 (BASICO 0.93)"}
    return [dict(base, engine=e, engine_version=versions[e], status=s)
            for e, s in statuses.items()]


def _result(notes, rows):
    from bench import summary

    rows = a.sole_evidence(notes, [a.annotate(notes, r) for r in rows])
    return summary.bngsim_result(rows, ["ssa"]), rows


def test_member_9_is_correct_by_attribution_only_on_the_bngsim_it_was_checked_on():
    notes = a.load(REPO / "published")
    both = {"run_network": "n/a", "roadrunner": "DIFF", "copasi": "DIFF"}
    result, _ = _result(notes, _job_rows(PROCTOR2007, both, "0.19.0"))
    assert result == ("correct", "attributed")
    # A later BNGsim (say one that fired every event at t = 0) disagreeing with both
    # references is no longer counted correct: the DIFFs stand until someone looks again.
    result, rows = _result(notes, _job_rows(PROCTOR2007, both, "0.20.0"))
    assert result == ("wrong", "DIFF")
    assert not any(r.get("attributed_to") for r in rows)
    # A record that does not say which BNGsim ran is not that BNGsim either.
    assert _result(notes, _job_rows(PROCTOR2007, both, None))[0] == ("wrong", "DIFF")


def test_member_4s_attribution_needs_no_bngsim_version_while_copasi_agrees():
    notes = a.load(REPO / "published")
    for v in ("0.19.0", "0.20.0"):
        result, rows = _result(notes, _job_rows(
            PROCTOR2017, {"roadrunner": "DIFF", "copasi": "ok"}, v))
        assert result == ("correct", "attributed")
        assert rows[0]["attributed_to"] == "reference"
        # A wrong BNGsim that COPASI disagrees with too reads wrong, attributed or not.
        assert _result(notes, _job_rows(
            PROCTOR2017, {"roadrunner": "DIFF", "copasi": "DIFF"}, v))[0] == ("wrong", "DIFF")


def test_an_entry_without_a_bngsim_version_is_never_a_jobs_only_evidence():
    notes = _notes(diffs=[_diff()])
    rows = [_row(bngsim_version="0.19.0"), _row(engine="copasi", status="crash")]
    out = a.sole_evidence(notes, [a.annotate(notes, r) for r in rows])
    assert out[0]["attributed_to"] is None and out[0]["attribution"] is None
    # Beside a reference that agrees, it applies as before.
    rows = [_row(bngsim_version="0.19.0"), _row(engine="copasi", status="ok")]
    out = a.sole_evidence(notes, [a.annotate(notes, r) for r in rows])
    assert out[0]["attributed_to"] == "reference"
    # Named, it holds for those versions only.
    named = _notes(diffs=[_diff(bngsim=["0.19.0", "0.19.1"])])
    assert named.diffs[0].bngsim == ("0.19.0", "0.19.1")
    for v, expect in (("0.19.1", "reference"), ("0.20.0", None)):
        out = a.sole_evidence(named, [a.annotate(named, _row(bngsim_version=v))])
        assert out[0]["attributed_to"] == expect


@pytest.mark.parametrize("own", ["bngsim_ssa", "exact@nc=100", "engine_free"])
def test_bngsims_own_agreement_does_not_stand_in_for_another_tools(own):
    # BNGsim agreeing with its own SSA, its own exact PSA check or the engine-free
    # steady-state checks checks nothing BNGsim did not: the scoped entry is still the
    # job's only evidence.
    notes = _notes(diffs=[_diff(bngsim=["0.19.0"])])
    from bench import summary

    for v, expect in (("0.19.0", ("correct", "attributed")), ("0.20.0", ("wrong", "DIFF"))):
        rows = [dict(_row(bngsim_version=v), outcome="DIFF"),
                dict(_row(engine=own, engine_version=None, status="ok", bngsim_version=v),
                     outcome="DIFF")]
        rows = a.sole_evidence(notes, [a.annotate(notes, r) for r in rows])
        assert summary.bngsim_result(rows, ["ode"]) == expect, (own, v)
    # Another tool agreeing does stand: the entry applies on any BNGsim.
    rows = [_row(bngsim_version="0.20.0"), _row(engine="copasi", status="ok")]
    assert a.sole_evidence(notes, [a.annotate(notes, r) for r in rows])[0][
        "attributed_to"] == "reference"


def test_rohrs_2018_beside_its_own_ssa_holds_only_for_the_bngsim_it_was_checked_on():
    # nf-xml-signaling's Rohrs 2018: BNGsim agrees with its own SSA; NFsim DIFFs,
    # attributed. With NFsim giving no verdict on a later BNGsim, nothing is left that
    # the entry could hold for.
    from bench import summary

    notes = a.load(REPO / "published")
    for setting in ("nf_exact", "nf_reject"):
        for v, rest, expect in (
                ("0.17.2", {"nfsim": ("1.14.3", "DIFF")}, ("correct", "attributed")),
                ("0.20.0", {"nfsim": ("2.0.1", "timeout")}, ("wrong", "DIFF"))):
            base = {"suite": "nf-xml-signaling", "problem": "car_cd3zeta_phosphorylation_rohrs2018",
                    "setting": setting, "outcome": "DIFF", "bngsim_version": v}
            engines = {"bngsim_ssa": (None, "ok"),
                       "run_network": ("2.9.5", "crash"), **rest}
            rows = [dict(base, engine=e, engine_version=ev, status=st)
                    for e, (ev, st) in engines.items()]
            rows = a.sole_evidence(notes, [a.annotate(notes, r) for r in rows])
            assert summary.bngsim_result(rows, ["nf"]) == expect, (setting, v)


def test_every_committed_entry_that_is_its_jobs_only_evidence_names_its_bngsim():
    # The committed snapshots read the same with the rule as without it: each entry
    # that is a job's only evidence there names the BNGsim the snapshot ran.
    import csv

    notes = a.load(REPO / "published")
    for path in sorted((REPO / "published").glob("*/bngsim-*/correctness.csv")):
        with open(path, encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        version = path.parent.name.split("-")[1]
        jobs: dict = {}
        for r in rows:
            jobs.setdefault((r["problem"], r["setting"]), []).append(
                {**r, "bngsim_version": version, "attributed_to": None})
        for key, job in jobs.items():
            annotated = [a.annotate(notes, r) for r in job]
            kept = a.sole_evidence(notes, annotated)
            assert [r.get("attributed_to") for r in kept] == \
                [r.get("attributed_to") for r in annotated], (path.parent.parent.name, key)
