"""SBML processing success across the simulators that read it.

The study has two parts, kept separate:

* **Conversion** of every corpus model to a ``.net`` by BNGsim
  (``sbml_to_bngl`` + BNG2.pl) and by BNG3 (``from_sbml`` + ``write_net``).
* **Simulation** of every model with a state species, independently through
  each simulator's own SBML path (BNGsim `Model.from_sbml`, BNG3 `from_sbml`
  with its native backend, and the other engines' SBML readers).

Every simulator has its own denominator. A COPASI or AMICI failure is that
simulator's failure, not a BNG2/BNG3 conversion failure, and pairwise agreement
is measured only where both simulators succeeded.

The accounting tests are fast and run in the ordinary suite. The real corpus
study is integration-marked and opt-in (``SBML_SUCCESS_RUN=1``); set
``SBML_SUCCESS_FULL=1`` to run all BioModels rather than the small default
sample, ``SBML_SUCCESS_WORKERS`` to parallelize it, and ``SBML_SUCCESS_OUT``
to keep its JSON and Markdown report.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from bench import env, sbml_success

REPO = Path(__file__).resolve().parents[1]


def _record(model: str, *, simple: bool = True, conversion=None, simulation=None,
            agreement=None) -> dict:
    return {"id": model, "simple_protocol": simple, "state_species": 1,
            "conversion": conversion or {}, "simulation": simulation or {},
            "agreement": agreement or {}}


def test_each_simulators_success_rate_has_its_own_denominator():
    records = [
        _record("m1", conversion={"bngsim": {"success": True},
                                  "bng3": {"success": True}},
                simulation={"bngsim": {"success": True},
                            "bng3": {"success": True},
                            "roadrunner": {"success": False},
                            "amici": {"success": True},
                            "copasi": {"success": True}},
                agreement={"bngsim-bng3": True, "bngsim-roadrunner": None,
                           "bngsim-amici": True, "bngsim-copasi": True,
                           "bng3-roadrunner": None, "bng3-amici": True,
                           "bng3-copasi": True, "roadrunner-amici": None,
                           "roadrunner-copasi": None, "amici-copasi": True}),
        _record("m2", conversion={"bngsim": {"success": True},
                                  "bng3": {"success": False}},
                simulation={e: {"success": True} for e in sbml_success.ENGINES},
                agreement={f"{a}-{b}": True for a, b in sbml_success.PAIRS}),
        _record("m3", simple=False,
                conversion={"bngsim": {"success": True},
                           "bng3": {"success": False}},
                simulation={}),
    ]
    s = sbml_success.summarize(records)
    # Conversion is over the whole corpus, including the non-simple model.
    assert s["conversion"]["bngsim"] == {"success": 3, "attempted": 3,
                                         "rate": 1.0}
    assert s["conversion"]["bng3"] == {"success": 1, "attempted": 3,
                                       "rate": 1 / 3}
    # Native SBML simulation is attempted on every model, independently.
    assert s["simple_protocols"] == 2
    assert s["simulation"]["bngsim"] == {"success": 2, "attempted": 3,
                                         "rate": 2 / 3}
    assert s["simulation"]["roadrunner"] == {"success": 1, "attempted": 3,
                                             "rate": 1 / 3}
    # A failed reference does not shrink another pair's denominator.
    assert s["agreement"]["bngsim-bng3"] == {
        "agree": 2, "compared": 2, "disagree": 0, "rate": 1.0}
    assert s["agreement"]["bngsim-roadrunner"] == {
        "agree": 1, "compared": 1, "disagree": 0, "rate": 1.0}
    assert s["agreement"]["roadrunner-copasi"] == {
        "agree": 1, "compared": 1, "disagree": 0, "rate": 1.0}
    # The all-five subset is only the model where every engine succeeded.
    assert s["all_five"] == {"success": 1, "agree": 1, "rate": 1.0}


def test_a_missing_engine_record_is_a_failure_not_a_smaller_denominator():
    records = [_record("m1", simulation={"bngsim": {"success": True}},
                       conversion={"bngsim": {"success": True}})]
    s = sbml_success.summarize(records)
    assert s["conversion"]["bngsim"] == {"success": 1, "attempted": 1,
                                         "rate": 1.0}
    assert s["conversion"]["bng3"] == {"success": 0, "attempted": 1, "rate": 0.0}
    assert s["simulation"]["bngsim"] == {"success": 1, "attempted": 1,
                                         "rate": 1.0}
    for engine in ("bng3", "roadrunner", "amici", "copasi"):
        assert s["simulation"][engine] == {"success": 0, "attempted": 1,
                                           "rate": 0.0}
    assert s["agreement"]["bngsim-bng3"]["compared"] == 0


def test_no_state_species_is_not_an_engine_failure():
    records = [
        _record("m1", conversion={"bngsim": {"success": True},
                                  "bng3": {"success": True}},
                simulation={e: {"success": True} for e in sbml_success.ENGINES},
                agreement={f"{a}-{b}": True for a, b in sbml_success.PAIRS}),
        _record("m2", conversion={"bngsim": {"success": True},
                                  "bng3": {"success": True}},
                simulation={e: {"success": None, "not_applicable": True}
                            for e in sbml_success.ENGINES}),
    ]
    records[1]["no_state_species"] = True
    s = sbml_success.summarize(records)
    assert s["no_state_species"] == 1
    for engine in sbml_success.ENGINES:
        assert s["simulation"][engine] == {"success": 1, "attempted": 1,
                                           "rate": 1.0}
    assert s["all_five"] == {"success": 1, "agree": 1, "rate": 1.0}


def test_conversion_only_reports_no_simulation_rates():
    records = [_record("m1", conversion={"bngsim": {"success": True},
                                         "bng3": {"success": False}})]
    s = sbml_success.summarize(records, conversion_only=True)
    assert s["conversion"]["bng3"]["rate"] == 0.0
    assert s["simulation"] == {} and s["agreement"] == {}


def test_the_common_protocol_excludes_what_the_net_drivers_cannot_run():
    census = {"compared_species": 2, "events": 0}
    proto = {"t_start": 0.0, "t_end": 10.0, "n_steps": 10,
             "rtol": 1e-9, "atol": 1e-12}
    assert sbml_success._common_protocol(proto, census) == (True, "")
    assert sbml_success._common_protocol(
        {**proto, "output_start": 2.0}, census)[0] is False
    assert sbml_success._common_protocol(
        {**proto, "max_step": 0.1}, census)[0] is False
    assert sbml_success._common_protocol(
        {**proto, "reduced_model": True}, census)[0] is False
    assert sbml_success._common_protocol(
        proto, {"compared_species": 2, "events": 1})[0] is False
    assert sbml_success._common_protocol(
        proto, {"compared_species": 0, "events": 0})[0] is False


def test_the_report_names_every_simulator_and_pair():
    records = [_record("m1", conversion={"bngsim": {"success": True},
                                         "bng3": {"success": True}},
                       simulation={e: {"success": True}
                                   for e in sbml_success.ENGINES},
                       agreement={f"{a}-{b}": True for a, b in sbml_success.PAIRS})]
    text = sbml_success.render(sbml_success.summarize(records))
    for engine in sbml_success.ENGINES:
        assert engine in text
    for a, b in sbml_success.PAIRS:
        assert f"{a} vs {b}" in text
    assert "All five simulators succeeded on 1 models" in text


@pytest.mark.integration
def test_sbml_success_rates_over_the_corpus(tmp_path):
    """The study itself: conversion of every selected model, simulation of the
    common-protocol subset, and each engine's success and pairwise agreement.
    A small sample by default; ``SBML_SUCCESS_FULL=1`` runs the whole corpus."""
    if not os.environ.get("SBML_SUCCESS_RUN"):
        pytest.skip("set SBML_SUCCESS_RUN=1 to run the SBML success study")
    if env.bngpath() is None:
        pytest.skip("BioNetGen is not installed; run `pixi run fetch-bionetgen`")
    if not env.bng3_identity().get("version"):
        pytest.skip("BioNetGen 3 is not installed")
    cache = Path(os.environ.get("SBML_SUCCESS_CACHE", REPO / ".cache"))
    full = os.environ.get("SBML_SUCCESS_FULL") == "1"
    sample = None if full else int(os.environ.get("SBML_SUCCESS_SAMPLE", "4"))
    workers = int(os.environ.get("SBML_SUCCESS_WORKERS", "1"))
    entries = sbml_success.corpus_entries(REPO, sample=sample)
    records = sbml_success.run_study(
        entries, cache=cache, work=tmp_path / "work",
        engine_budget=float(os.environ.get("SBML_SUCCESS_BUDGET", "300")),
        workers=workers)
    summary = sbml_success.summarize(records)
    text = sbml_success.render(summary)
    print("\n" + text)

    # Every selected model is an attempt for both converters; every common-
    # protocol model is an attempt for every simulator. Rates are descriptive,
    # not thresholds: the study records what the installed engines can do.
    assert summary["models"] == len(entries)
    assert summary["simple_protocols"] <= len(entries)
    for engine in sbml_success.CONVERTERS:
        c = summary["conversion"][engine]
        assert c["attempted"] == len(entries)
        assert 0 <= c["success"] <= c["attempted"]
        assert c["rate"] == c["success"] / c["attempted"]
    for engine in sbml_success.ENGINES:
        s = summary["simulation"][engine]
        assert s["attempted"] == len(entries) - summary["no_state_species"]
        assert 0 <= s["success"] <= s["attempted"]
    for a, b in sbml_success.PAIRS:
        pair = summary["agreement"][f"{a}-{b}"]
        assert pair["compared"] <= min(summary["simulation"][a]["success"],
                                       summary["simulation"][b]["success"])
        assert pair["agree"] + pair["disagree"] == pair["compared"]

    out = os.environ.get("SBML_SUCCESS_OUT")
    if out:
        dest = Path(out)
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "summary.md").write_text(text, encoding="utf-8")
        (dest / "records.json").write_text(
            json.dumps({"summary": summary, "models": records}, indent=1) + "\n",
            encoding="utf-8")