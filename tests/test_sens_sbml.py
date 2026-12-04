"""The sens capability's SBML path (the sens-sbml suite): a PEtab problem read and
applied by the harness (bench.petab_problem), its spec, its jobs, and the committed
members' sensitivity sets re-derived from their pinned tables."""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pytest

from bench import fetch, gather, jobs as jobs_mod, specs
from bench.capabilities import sens, sens_sbml
from bench.petab_problem import PetabError, PetabProblem, state_species

REPO = Path(__file__).resolve().parents[1]

SBML = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level2/version4" level="2" version="4">
  <model id="toy">
    <listOfCompartments>
      <compartment id="cell" size="2"/>
    </listOfCompartments>
    <listOfSpecies>
      <species id="A" compartment="cell" initialConcentration="1"/>
      <species id="B" compartment="cell" initialConcentration="0"/>
      <species id="Btot" compartment="cell" initialConcentration="0"/>
      <species id="N" compartment="cell" initialAmount="4" hasOnlySubstanceUnits="true"/>
    </listOfSpecies>
    <listOfParameters>
      <parameter id="k1" value="1"/>
      <parameter id="k2" value="1"/>
      <parameter id="kz" value="1"/>
      <parameter id="A0" value="1"/>
      <parameter id="f" value="1"/>
    </listOfParameters>
    <listOfInitialAssignments>
      <initialAssignment symbol="A">
        <math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><times/><ci>A0</ci><ci>f</ci></apply>
        </math>
      </initialAssignment>
    </listOfInitialAssignments>
    <listOfRules>
      <assignmentRule variable="Btot">
        <math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><plus/><ci>B</ci><ci>A</ci></apply>
        </math>
      </assignmentRule>
    </listOfRules>
    <listOfReactions>
      <reaction id="r1" reversible="false">
        <listOfReactants><speciesReference species="A"/></listOfReactants>
        <listOfProducts><speciesReference species="B"/></listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><times/><ci>cell</ci><ci>k1</ci><ci>A</ci></apply>
        </math></kineticLaw>
      </reaction>
      <reaction id="r2" reversible="false">
        <listOfReactants><speciesReference species="B"/></listOfReactants>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><times/><ci>cell</ci><ci>k2</ci><ci>kz</ci><ci>B</ci></apply>
        </math></kineticLaw>
      </reaction>
    </listOfReactions>
  </model>
</sbml>
"""

PARAMETERS = """parameterId\tparameterScale\tlowerBound\tupperBound\tnominalValue\testimate
k1\tlog10\t0.001\t10\t0.5\t1
k2\tlin\t0.001\t10\t0.2\t1
kz\tlin\t0\t10\t0\t1
A0\tlin\t0\t10\t3\t0
scale_obs\tlog10\t0.1\t10\t2\t1
sd\tlog10\t0.01\t10\t0.1\t1
"""
CONDITIONS = """conditionId\tconditionName\tf\tB
c1\t\t1\t
c2\t\tA0\t0.5
"""
MEASUREMENTS = """observableId\tpreequilibrationConditionId\tsimulationConditionId\tmeasurement\ttime\tobservableParameters\tnoiseParameters
obs_B\t\tc1\t0.3\t2\tscale_obs\tsd
obs_B\t\tc1\t0.2\t1\tscale_obs\tsd
obs_B\t\tc1\t0.25\t1\tscale_obs\tsd
obs_A\t\tc2\t1.5\t2\t2.0\t0.2
obs_tot\tc1\tc2\t2.0\t1\t\t0.5
"""
OBSERVABLES = """observableId\tobservableFormula\tnoiseFormula\tobservableTransformation\tnoiseDistribution
obs_B\tobservableParameter1_obs_B * B\tnoiseParameter1_obs_B\tlin\tnormal
obs_A\tA * observableParameter1_obs_A\tnoiseParameter1_obs_A\tlog10\tnormal
obs_tot\tBtot^2 + k2\tnoiseParameter1_obs_tot\tlin\tlaplace
"""


@pytest.fixture
def toy(tmp_path):
    files = {}
    for name, text in (("model.xml", SBML), ("parameters.tsv", PARAMETERS),
                       ("conditions.tsv", CONDITIONS), ("measurements.tsv", MEASUREMENTS),
                       ("observables.tsv", OBSERVABLES)):
        files[name] = tmp_path / name
        files[name].write_text(text, encoding="utf-8")
    return PetabProblem(files["model.xml"], files["conditions.tsv"], files["measurements.tsv"],
                        files["observables.tsv"], files["parameters.tsv"])


def test_the_sensitivity_set_is_the_estimated_sbml_parameters_that_reach_the_state(toy):
    params, excluded = toy.sensitivity_parameters()
    assert params == ["k1", "k2"]
    assert set(excluded) == {"kz", "scale_obs", "sd"}
    assert "zero" in excluded["kz"] and "not an SBML parameter" in excluded["sd"]
    assert state_species(toy.model) == ["A", "B", "N"]


def test_conditions_are_the_measurement_tables_pairs_with_their_overrides(toy):
    ids = [c.id for c in toy.conditions]
    assert ids == ["c1", "c2", "c1:c2"]
    c1, c2, pre = toy.conditions
    # The table's nominal values override the SBML's; a condition cell may name a
    # parameter-table id, which stands for its nominal value.
    assert c1.parameters == {"k1": 0.5, "k2": 0.2, "kz": 0.0, "A0": 3.0, "f": 1.0}
    assert c2.parameters["f"] == 3.0
    assert c1.species == {} and c2.species == {"B": 0.5}
    assert c1.times.tolist() == [1.0, 2.0]
    assert pre.preeq == "c1" and pre.preeq_parameters["f"] == 1.0 and pre.parameters["f"] == 3.0
    assert [r.time_index for r in toy.rows[:3]] == [1, 0, 0]


def test_observables_and_the_likelihood_follow_petab(toy):
    params = ["k1", "k2"]
    om = toy.output_model(["A", "B", "N"], params)
    rng = np.random.default_rng(1)
    X = [rng.uniform(0.5, 2.0, (c.times.size, 3)) for c in toy.conditions]
    S = [rng.normal(size=(c.times.size, 3, 2)) for c in toy.conditions]
    out = om.evaluate(X, S)
    # obs_B = scale * B, scale from the parameter table (nominal 2).
    assert out["y"][0] == pytest.approx(2.0 * X[0][1, 1])
    assert out["sy"][0] == pytest.approx(2.0 * S[0][1, 1])
    assert out["sigma"][0] == pytest.approx(0.1) and np.all(out["ssigma"][0] == 0)
    # obs_A reads a numeric override; obs_tot expands the rule Btot = B + A and reads
    # k2 itself, so its sensitivity has an explicit term in k2.
    assert out["y"][3] == pytest.approx(2.0 * X[1][0, 0])
    btot = X[2][0, 0] + X[2][0, 1]
    assert out["y"][4] == pytest.approx(btot ** 2 + 0.2)
    dbtot = S[2][0, 0] + S[2][0, 1]
    assert out["sy"][4] == pytest.approx(2 * btot * dbtot + np.array([0.0, 1.0]))
    lik = om.likelihood(out)
    want, want_amici = 0.0, 0.0
    for j, (m, sg) in enumerate(((0.3, 0.1), (0.2, 0.1), (0.25, 0.1))):
        r = (out["y"][j] - m) / sg
        want += -0.5 * math.log(2 * math.pi * sg ** 2) - 0.5 * r ** 2
    want_amici = want
    m, sg, s = 1.5, 0.2, out["y"][3]
    r = (math.log10(s) - math.log10(m)) / sg
    base = -0.5 * math.log(2 * math.pi * sg ** 2) - 0.5 * r ** 2
    want += base - math.log(m * math.log(10))
    want_amici += base
    m, sg, s = 2.0, 0.5, out["y"][4]
    lap = -math.log(2 * sg) - abs(s - m) / sg
    want += lap
    want_amici += lap
    assert lik["llh"] == pytest.approx(want)
    assert lik["llh_without_log_jacobian"] == pytest.approx(want_amici)
    # The gradient is the chain rule through each row's value (sigma is constant here).
    grad = sum(-(out["y"][j] - m) / sg ** 2 * out["sy"][j]
               for j, (m, sg) in enumerate(((0.3, 0.1), (0.2, 0.1), (0.25, 0.1))))
    r = (math.log10(out["y"][3]) - math.log10(1.5)) / 0.2
    grad = grad - r / 0.2 / (out["y"][3] * math.log(10)) * out["sy"][3]
    grad = grad - math.copysign(1.0, out["y"][4] - 2.0) / 0.5 * out["sy"][4]
    assert lik["gradient"] == pytest.approx(grad)
    assert np.all(lik["gradient_magnitude"] >= np.abs(lik["gradient"]) - 1e-12)


def test_a_condition_table_column_that_is_no_model_entity_is_refused(tmp_path, toy):
    bad = tmp_path / "conditions_bad.tsv"
    bad.write_text("conditionId\tnosuch\nc1\t1\nc2\t2\n", encoding="utf-8")
    with pytest.raises(PetabError, match="nosuch"):
        PetabProblem(toy.sbml, bad, tmp_path / "measurements.tsv", tmp_path / "observables.tsv",
                     tmp_path / "parameters.tsv")


def test_an_estimated_condition_column_is_not_differentiated(tmp_path, toy):
    p = tmp_path / "parameters2.tsv"
    p.write_text(PARAMETERS + "f\tlin\t0\t10\t1\t1\n", encoding="utf-8")
    pp = PetabProblem(toy.sbml, tmp_path / "conditions.tsv", tmp_path / "measurements.tsv",
                      tmp_path / "observables.tsv", p)
    params, excluded = pp.sensitivity_parameters()
    assert params == ["k1", "k2"] and "condition-table column" in excluded["f"]


MEASUREMENT_HEADER = MEASUREMENTS.splitlines()[0]


def _with_measurements(tmp_path, toy, rows: str) -> PetabProblem:
    m = tmp_path / "measurements_other.tsv"
    m.write_text(MEASUREMENT_HEADER + "\n" + rows, encoding="utf-8")
    return PetabProblem(toy.sbml, tmp_path / "conditions.tsv", m, tmp_path / "observables.tsv",
                        tmp_path / "parameters.tsv")


def test_a_condition_measured_at_t_inf_is_read_as_a_steady_state(tmp_path, toy):
    pp = _with_measurements(tmp_path, toy, "obs_B\t\tc1\t0.3\tinf\tscale_obs\tsd\n"
                                           "obs_B\t\tc1\t0.2\tinf\tscale_obs\tsd\n"
                                           "obs_A\t\tc2\t1.5\t2\t2.0\t0.2\n")
    c1, c2 = pp.conditions
    assert c1.steady_state and c1.times.tolist() == [math.inf]
    assert not c2.steady_state and c2.times.tolist() == [2.0]
    assert [r.time_index for r in pp.rows] == [0, 0, 0]


@pytest.mark.parametrize("rows, message", [
    ("obs_B\t\tc1\t0.3\tinf\tscale_obs\tsd\nobs_B\t\tc1\t0.2\t1\tscale_obs\tsd\n",
     "beside finite times"),
    ("obs_B\t\tc1\t0.3\tnan\tscale_obs\tsd\n", "not a number"),
    ("obs_B\t\tc1\t0.3\t-inf\tscale_obs\tsd\n", "before t = 0"),
])
def test_a_measurement_time_the_harness_cannot_take_is_refused(tmp_path, toy, rows, message):
    with pytest.raises(PetabError, match=message):
        _with_measurements(tmp_path, toy, rows)


def test_the_outputs_and_the_likelihood_of_some_rows_only(toy):
    """An engine that ran some conditions only (the finite differences on a sample)."""
    om = toy.output_model(["A", "B", "N"], ["k1", "k2"])
    rng = np.random.default_rng(2)
    X = [rng.uniform(0.5, 2.0, (c.times.size, 3)) for c in toy.conditions]
    S = [rng.normal(size=(c.times.size, 3, 2)) for c in toy.conditions]
    full = om.evaluate(X, S)
    rows = [3, 4]  # the rows of c2 and c1:c2
    part = om.evaluate([None, X[1], X[2]], [None, S[1], S[2]], rows=rows)
    assert np.isnan(part["y"][:3]).all() and np.isnan(part["sy"][:3]).all()
    for key in ("y", "sy", "sigma", "ssigma"):
        assert part[key][rows] == pytest.approx(full[key][rows])
    some, rest = om.likelihood(part, rows=rows), om.likelihood(full, rows=[0, 1, 2])
    whole = om.likelihood(full)
    assert some["llh"] + rest["llh"] == pytest.approx(whole["llh"])
    assert some["gradient"] + rest["gradient"] == pytest.approx(whole["gradient"])


# --------------------------------------------------------------------------- #
# Specs and jobs
# --------------------------------------------------------------------------- #
@pytest.fixture
def petab_spec(spec_data):
    spec_data["layer"] = "core"
    spec_data["source"] = dict(spec_data["source"], path="Benchmark-Models/T/model.xml",
                               format="sbml")
    spec_data["petab"] = {role: {"path": f"Benchmark-Models/T/{role}.tsv", "sha256": "c" * 64}
                          for role in ("conditions", "measurements", "observables",
                                       "parameters")}
    spec_data["verification"] = {"kind": "author_file", "evidence": "the PEtab collection"}
    spec_data["capabilities"] = ["sens"]
    spec_data["protocol"] = {"sens": {"rtol": 1e-8, "atol": 1e-10, "parameters": ["k1", "k2"],
                                      "llh_reference": -1.5}}
    spec_data["size"] = {"species": 3, "reactions": 2, "conditions": 3}
    return spec_data


def test_a_petab_sens_spec_loads(petab_spec, write_spec):
    p = specs.load(write_spec(petab_spec))
    assert p.petab["conditions"]["path"].endswith("conditions.tsv")
    assert p.protocol_for("sens")["parameters"] == ["k1", "k2"]


@pytest.mark.parametrize("change, message", [
    (lambda d: d.pop("petab"), "PEtab problem"),
    (lambda d: d["petab"].pop("measurements"), "missing the measurements table"),
    (lambda d: d["petab"].update(extra={"path": "x.tsv", "sha256": "c" * 64}), "unknown table"),
    (lambda d: d["petab"]["conditions"].update(sha256="nothex"), "sha256"),
    (lambda d: d["protocol"]["sens"].update(t_end=10), "unknown key 't_end'"),
    (lambda d: d["protocol"]["sens"].pop("parameters"), "missing 'parameters'"),
    (lambda d: d["protocol"]["sens"].update(fd_rtol=1e-6), "fd_rtol"),
    (lambda d: d["protocol"]["sens"].update(sample=[1, 2]), "sample: must be a mapping"),
    (lambda d: d["protocol"]["sens"].update(sample={"conditions": 2}), "missing 'seed'"),
    (lambda d: d["protocol"]["sens"].update(sample={"seed": -1, "conditions": 2}), "seed"),
    (lambda d: d["protocol"]["sens"].update(sample={"seed": 1}), "samples nothing"),
    (lambda d: d["protocol"]["sens"].update(sample={"seed": 1, "conditions": 0}),
     "conditions: a positive integer"),
    (lambda d: d["protocol"]["sens"].update(sample={"seed": 1, "fd_parameters": True}),
     "fd_parameters: a positive integer"),
    (lambda d: d["protocol"]["sens"].update(sample={"seed": 1, "parameters": 2}),
     "unknown key 'parameters'"),
])
def test_a_bad_petab_sens_spec_is_refused(petab_spec, write_spec, change, message):
    change(petab_spec)
    with pytest.raises(specs.SpecError, match=message):
        specs.load(write_spec(petab_spec))


def test_a_petab_block_needs_an_sbml_source(petab_spec, write_spec):
    petab_spec["source"]["format"] = "bngl"
    petab_spec["protocol"] = {"sens": {"netgen": "generate_network({overwrite=>1})",
                                       "t_end": 1, "n_steps": 2, "rtol": 1e-8, "atol": 1e-8,
                                       "parameters": "independent"}}
    with pytest.raises(specs.SpecError, match="only an SBML source"):
        specs.load(write_spec(petab_spec))


def test_sens_sbml_is_a_registered_suite_of_sbml_models():
    assert specs.SUITES["sens-sbml"] == ("sens", ("sbml",))


def test_a_petab_problem_gets_the_sbml_paths_jobs(petab_spec, write_spec):
    p = specs.load(write_spec(petab_spec))
    js = sens.jobs(p)
    assert [j.kind for j in js] == ["correctness", "timing"]
    assert {j.engines for j in js} == {"bngsim-vs-amici-fd_roadrunner"}
    c, t = js
    assert t.requires == c.id
    assert c.definition["input"]["format"] == "sbml"
    assert set(c.definition["petab_sha256"]) == {"conditions", "measurements", "observables",
                                                  "parameters"}
    assert c.definition["protocol"]["fd_atol"] == pytest.approx(1e-12)
    assert "verdict" in c.definition and "timing" in t.definition
    assert c.definition["verdict"]["gradient_tol"] == sens_sbml.VERDICT["gradient_tol"]


def test_a_sample_is_part_of_the_job_definition_only_where_a_spec_sets_one(petab_spec,
                                                                           write_spec):
    whole, _ = sens.jobs(specs.load(write_spec(petab_spec)))
    assert "sample" not in whole.definition["protocol"]
    petab_spec["protocol"]["sens"]["sample"] = {"seed": 4, "conditions": 1}
    part, _ = sens.jobs(specs.load(write_spec(petab_spec)))
    assert part.definition["protocol"]["sample"] == {"seed": 4, "conditions": 1}
    assert part.id == whole.id and jobs_mod.digest(part.definition) != \
        jobs_mod.digest(whole.definition)


def test_the_plan_counts_only_the_sampled_finite_differences(petab_spec, write_spec):
    whole = sens_sbml.engine_seconds(specs.load(write_spec(petab_spec)))
    petab_spec["protocol"]["sens"]["sample"] = {"seed": 1, "conditions": 1, "fd_parameters": 1}
    part = sens_sbml.engine_seconds(specs.load(write_spec(petab_spec)))
    # The spec: 2 reactions, 3 conditions, 2 parameters; one of each sampled.
    per_condition = 0.003 + 2e-5 * 2 ** 1.5
    assert whole["fd_roadrunner"] == pytest.approx(2.0 + 9 * 3.0 * 3 * per_condition)
    assert part["fd_roadrunner"] == pytest.approx(2.0 + 5 * 3.0 * 1 * per_condition)
    # BNGsim and AMICI still run every condition and parameter (the gradient check).
    assert {k: v for k, v in part.items() if k != "fd_roadrunner"} == \
        {k: v for k, v in whole.items() if k != "fd_roadrunner"}


def test_a_sample_is_drawn_by_rank_nested_and_in_the_lists_own_order():
    names = [f"p{i}" for i in range(40)]
    s5, s10 = sens_sbml.sampled(names, 5, 64), sens_sbml.sampled(names, 10, 64)
    assert len(s5) == 5 and len(s10) == 10 and set(s5) <= set(s10)
    assert s10 == [n for n in names if n in s10]
    # The draw does not depend on how the list is ordered, only on the seed.
    assert sens_sbml.sampled(names[::-1], 5, 64) == s5[::-1]
    assert sens_sbml.sampled(names, 5, 65) != s5
    assert sens_sbml.sampled(names, None, 64) == names == sens_sbml.sampled(names, 40, 64)
    # The rule itself, pinned: changing it would change every recorded sample.
    assert sens_sbml.sampled(list("abcde"), 2, 64) == ["b", "c"]


@pytest.fixture
def toy_prep(tmp_path, petab_spec, write_spec, monkeypatch):
    """``sens_sbml.prepare`` on the toy problem, its files in place of the pinned ones."""
    def make(sample=None, measurements=MEASUREMENTS):
        d = tmp_path / "toy"
        d.mkdir(exist_ok=True)
        files = {}
        for role, name, text in (("sbml", "model.xml", SBML),
                                 ("parameters", "parameters.tsv", PARAMETERS),
                                 ("conditions", "conditions.tsv", CONDITIONS),
                                 ("measurements", "measurements.tsv", measurements),
                                 ("observables", "observables.tsv", OBSERVABLES)):
            files[role] = d / name
            files[role].write_text(text, encoding="utf-8")
        data = {**petab_spec, "protocol": {"sens": dict(petab_spec["protocol"]["sens"])}}
        if sample:
            data["protocol"]["sens"]["sample"] = sample
        problem = specs.load(write_spec(data))
        monkeypatch.setattr(sens_sbml, "_fetch_petab", lambda *_: files)
        return sens_sbml.prepare(problem, {"workdir": str(tmp_path)})
    return make


def test_steady_state_measurements_are_refused_until_the_suite_takes_them(toy_prep):
    rows = MEASUREMENT_HEADER + "\nobs_B\t\tc1\t0.3\tinf\tscale_obs\tsd\n"
    with pytest.raises(PetabError, match=r"1 condition\(s\) measured at t = inf .*c1"):
        toy_prep(measurements=rows)


def test_without_a_sample_the_verdict_reads_every_condition(toy_prep):
    prep = toy_prep()
    assert prep["verdict"] == [0, 1, 2] and prep["verdict_rows"] == [0, 1, 2, 3, 4]
    assert not prep["sampled_conditions"] and not prep["sampled_fd"]
    assert prep["fd_params"] == ["k1", "k2"] and "sample" not in prep["info"]


def test_a_sample_sets_the_verdicts_conditions_and_the_moved_parameters(toy_prep):
    # Seed 4 draws c1 of (c1, c2, c1:c2) and k2 of (k1, k2).
    prep = toy_prep({"seed": 4, "conditions": 1, "fd_parameters": 1})
    pp = prep["petab"]
    assert [pp.conditions[k].id for k in prep["verdict"]] == ["c1"]
    assert prep["fd_params"] == ["k2"] and prep["sampled_conditions"] and prep["sampled_fd"]
    assert prep["verdict_rows"] == [0, 1, 2]
    # The outputs' time axis is c1's alone, and only its rows have observable cells;
    # its replicate row (2, at t = 1 like row 1) is not read.
    assert [t.tolist() for t in prep["times"]] == [[1.0, 2.0]]
    assert prep["cells"] == [(0, 1, 0), (1, 0, 0)]
    assert prep["info"]["sample"] == {
        "seed": 4, "drawn": "the first k of each list ranked by sha256 of '<seed>:<id>'",
        "conditions": ["c1"], "of_conditions": 3, "fd_parameters": ["k2"], "of_parameters": 2}


def test_a_parameter_the_finite_differences_did_not_move_is_not_judged(toy_prep):
    # Seed 7 draws c1 and c2 of three conditions, and k2 of (k1, k2).
    prep = toy_prep({"seed": 7, "conditions": 2, "fd_parameters": 1})
    pp, om = prep["petab"], prep["output_model"]
    assert prep["verdict"] == [0, 1] and prep["fd_params"] == ["k2"]
    rng = np.random.default_rng(3)
    X = [rng.uniform(0.5, 2.0, (c.times.size, 3)) for c in pp.conditions]
    S = [rng.normal(size=(c.times.size, 3, 2)) for c in pp.conditions]
    out = om.evaluate(X, S)
    sig, y = sens_sbml.output_tensors(prep, X, S, out["y"], out["sy"])
    assert sig.shape == (3, 3 + len(prep["observables"]), 2)  # c1's two times, c2's one
    bn = sens_sbml.Run(sig, y, np.ones(2, bool))
    # The finite differences ran c1 and c2 only, and moved k2 only: k1's column is NaN.
    moved = np.array([False, True])
    Xf = [X[0], X[1], None]
    Sf = [np.where(moved, S[0], np.nan), np.where(moved, S[1], np.nan), None]
    of = om.evaluate(Xf, Sf, rows=prep["verdict_rows"])
    sig_f, y_f = sens_sbml.output_tensors(prep, Xf, Sf, of["y"], of["sy"])
    fd = sens_sbml.Run(sig_f, y_f, moved, np.zeros_like(sig_f))
    c = sens_sbml.judge(bn, fd, atol=1e-10)
    assert c.passed and not c.judged[:, 0].any() and c.judged[:, 1].any()
    s = sens_sbml.summary(c, prep, bn, fd)
    assert s["params_judged"] == ["k2"] and s["worst"]["condition"] in ("c1", "c2")


def test_libroadrunner_refutes_an_amici_likelihood_only_where_it_solved():
    refuted = sens_sbml.amici_llh_refuted
    assert refuted({"llh_vs_fd_roadrunner_nominal": {"passed": True}})
    assert not refuted({"llh_vs_fd_roadrunner_nominal": {"passed": False}})
    assert not refuted({"llh_vs_fd_roadrunner_nominal": {"passed": None}})
    assert not refuted({})
    # With a sample, libRoadRunner solved the sampled conditions only: AMICI must
    # disagree with BNGsim there, and agree on the rest, which no third engine solved.
    for sampled, rest, want in ((False, True, True), (True, True, False),
                                (False, False, False), (True, False, False)):
        assert refuted({"llh_vs_fd_roadrunner_nominal": {"passed": True},
                        "llh_vs_amici_sampled": {"passed": sampled},
                        "llh_vs_amici_unsampled": {"passed": rest}}) is want


@pytest.fixture
def toy_job(toy_prep, tmp_path, petab_spec, write_spec, monkeypatch):
    """``sens_sbml.run_correctness`` on the toy problem, every engine's output the same
    unless ``edit(outputs, prep)`` changes one."""
    def run(sample, edit=lambda outputs, prep: None):
        prep = toy_prep(sample)
        om = prep["output_model"]
        rng = np.random.default_rng(3)
        X = [rng.uniform(0.5, 2.0, (c.times.size, 3)) for c in prep["petab"].conditions]
        S = [rng.normal(size=(c.times.size, 3, 2)) for c in prep["petab"].conditions]
        out = om.evaluate(X, S)
        lik = om.likelihood(out)
        sig, y = sens_sbml.output_tensors(prep, X, S, out["y"], out["sy"])
        packed = np.concatenate([sig, y[:, :, None]], axis=2)
        part = om.likelihood(out, rows=prep["verdict_rows"])["llh"]
        moved = [p in prep["fd_params"] for p in prep["params"]]
        fd_sig = np.where(np.array(moved), sig, np.nan)

        def output(trajectory, **config):
            return {"trajectory": trajectory, "seconds": 0.0, "config": {
                "llh": lik["llh"], "llh_sampled": part, "gradient": lik["gradient"].tolist(),
                "gradient_magnitude": lik["gradient_magnitude"].tolist(), **config}}

        outputs = {name: output(packed.copy()) for name in sens_sbml.CONFIGURATIONS}
        outputs["amici"] = output(packed.copy(), covered=[True, True])
        outputs["fd_roadrunner"] = output(
            np.concatenate([fd_sig, fd_sig, y[:, :, None]], axis=2), covered=moved,
            llh=part if prep["sampled_conditions"] else lik["llh"])
        edit(outputs, prep)
        monkeypatch.setattr(sens_sbml, "run_isolated",
                            lambda fn, budget, workdir: outputs[Path(workdir).name])
        data = {**petab_spec, "protocol": {"sens": dict(petab_spec["protocol"]["sens"])}}
        if sample:
            data["protocol"]["sens"]["sample"] = sample
        problem = specs.load(write_spec(data))
        return sens_sbml.run_correctness(sens_sbml.jobs(problem)[0], problem,
                                         {"workdir": str(tmp_path), "engine_budget_seconds": 60})
    return run


ONE_CONDITION = {"seed": 4, "conditions": 1, "fd_parameters": 1}  # c1 and k2
ONE_FD_PARAMETER = {"seed": 4, "fd_parameters": 1}  # every condition, k2


def _amici_llh(whole, sampled):
    def edit(outputs, prep):
        outputs["amici"]["config"]["llh"] += whole
        outputs["amici"]["config"]["llh_sampled"] += sampled
    return edit


def _amici_k2_wrong(outputs, prep):
    """AMICI's k2 columns, which the finite differences vouch for BNGsim on."""
    outputs["amici"]["trajectory"][:, :, prep["params"].index("k2")] *= 1.5


def _gradient(outputs, prep, names, param):
    for name in names:
        config = outputs[name]["config"]
        config["gradient"][prep["params"].index(param)] += \
            50.0 * max(abs(x) for x in config["gradient_magnitude"])


def test_a_sampled_job_on_agreeing_engines_is_a_pass(toy_job):
    for sample in (None, ONE_CONDITION, ONE_FD_PARAMETER):
        assert toy_job(sample)["outcome"] == "PASS"


def test_a_likelihood_disagreement_outside_the_sample_is_not_refuted(toy_job):
    # The whole disagreement is AMICI's on the sampled rows: libRoadRunner refutes it.
    assert toy_job(ONE_CONDITION, _amici_llh(-0.01, -0.01))["outcome"] == "REFERENCE_FAILED"
    # 100 more on the rows libRoadRunner did not solve: nobody refutes that.
    rec = toy_job(ONE_CONDITION, _amici_llh(-100.01, -0.01))
    checks = rec["measurements"]["problem_checks"]
    assert rec["outcome"] == "DIFF" and checks["llh_vs_amici_unsampled"]["passed"] is False


def test_a_gradient_disagreement_with_sampled_conditions_is_not_excused(toy_job):
    def edit(outputs, prep):  # AMICI's own gradient in k2 goes with its columns
        _amici_k2_wrong(outputs, prep)
        _gradient(outputs, prep, ["amici"], "k2")
    rec = toy_job(ONE_CONDITION, edit)
    assert rec["verdicts"]["amici"]["refuted_by"] == ["fd_roadrunner"]
    assert rec["outcome"] == "DIFF"
    # The record says the disagreement is all in the refuted parameters' components.
    assert rec["measurements"]["problem_checks"][
        "gradient_vs_amici_unrefuted_parameters"]["passed"] is True


def test_with_every_condition_a_refutation_excuses_only_its_own_parameters_gradient(toy_job):
    def own(outputs, prep):
        _amici_k2_wrong(outputs, prep)
        _gradient(outputs, prep, ["amici"], "k2")
    assert toy_job(ONE_FD_PARAMETER, own)["outcome"] == "REFERENCE_FAILED"

    def other(outputs, prep):  # and BNGsim's gradient in k1, whose columns nobody refuted
        _amici_k2_wrong(outputs, prep)
        _gradient(outputs, prep, list(sens_sbml.CONFIGURATIONS), "k1")
    assert toy_job(ONE_FD_PARAMETER, other)["outcome"] == "DIFF"


def test_the_second_configurations_likelihood_and_gradient_are_checked_with_a_sample(toy_job):
    second = next(n for n in sens_sbml.CONFIGURATIONS
                  if n != sens_sbml.DEFAULT_CONFIGURATION)

    def llh(outputs, prep):
        outputs[second]["config"]["llh"] -= 100.0

    def gradient(outputs, prep):
        _gradient(outputs, prep, [second], "k1")
    for edit in (llh, gradient):
        assert toy_job(ONE_CONDITION, edit)["outcome"] == "DIFF"
        # With every condition compared the columns carry the check.
        assert toy_job(ONE_FD_PARAMETER, edit)["outcome"] == "PASS"
        assert toy_job(None, edit)["outcome"] == "PASS"


def test_a_published_row_says_its_verdict_was_sampled(toy_job, petab_spec, write_spec):
    job = sens_sbml.jobs(specs.load(write_spec(petab_spec)))[0]
    assert gather._row(job, toy_job(ONE_CONDITION), True)["sample"] == {
        "conditions": 1, "of_conditions": 3, "fd_parameters": 1, "of_parameters": 2}
    assert "sample" not in gather._row(job, toy_job(None), True)

    # A DIFF of the second configuration's likelihood is named in its row.
    second = next(n for n in sens_sbml.CONFIGURATIONS
                  if n != sens_sbml.DEFAULT_CONFIGURATION)

    def llh(outputs, prep):
        outputs[second]["config"]["llh"] -= 100.0
    row = gather._row(job, toy_job(ONE_CONDITION, llh), True)
    assert row["outcome"] == "DIFF" and row["configurations"][second]["passed"] is False
    row = gather._row(job, toy_job(ONE_CONDITION), True)
    assert row["configurations"][second]["passed"] is True


def test_the_gradient_is_judged_against_its_own_size_not_a_cancelled_sum():
    scales = np.ones(2)
    # Near the fitted point the gradient is a small sum of large contributions; an
    # integration error far below the contributions is not a disagreement.
    bn, ref = np.array([1e-5, 2e-5]), np.array([1.2e-5, 2.1e-5])
    assert sens_sbml.gradient_check(bn, ref, scales, ["a", "b"])["passed"] is False
    ok = sens_sbml.gradient_check(bn, ref, scales, ["a", "b"], np.array([1.0, 0.5]))
    assert ok["passed"] is True and ok["semi_scaled_size"] == 1.0


# --------------------------------------------------------------------------- #
# The committed suite
# --------------------------------------------------------------------------- #
def _members():
    return specs.suite_members(specs.load_all(REPO / "problems")).get("sens-sbml", [])


def test_the_suite_has_ten_petab_members_at_the_pinned_commit():
    ms = _members()
    assert len(ms) == specs.SUITE_SIZE
    for m in ms:
        assert m.source["repo"] == "Benchmarking-Initiative/Benchmark-Models-PEtab"
        assert m.source["commit"] == "4d2085084b289f6215a95475b1ee639fd7d42283"
        assert set(m.petab) >= set(specs.PETAB_REQUIRED)
        assert all(f["path"].startswith(str(Path(m.source["path"]).parent))
                   for f in m.petab.values())


def _petab_problems():
    """Every sens spec on a PEtab problem: the suite's members and the core problems
    beside them (Isensee 2018, Froehlich 2018)."""
    return [p for p in specs.load_all(REPO / "problems")
            if p.petab and "sens" in (p.capabilities or [])]


def test_the_core_petab_problems_are_checked_too():
    ids = {p.id for p in _petab_problems()}
    assert {m.id for m in _members()} < ids
    assert {"pka_rii_phosphorylation_camp_isensee2018",
            "pan_cancer_drug_response_froehlich2018"} <= ids


@pytest.mark.parametrize("member", [m.id for m in _petab_problems()])
def test_each_petab_specs_sensitivity_set_is_rederived_from_its_pinned_tables(member):
    """D12: the spec writes the sensitivity set down; the pinned tables decide it."""
    m = next(p for p in _petab_problems() if p.id == member)
    cache = REPO / ".cache"
    files = {"sbml": fetch.model_cache_path(m.source, cache)}
    for role, f in m.petab.items():
        files[role] = fetch.model_cache_path({**m.source, "path": f["path"],
                                              "sha256": f["sha256"]}, cache)
    if not all(p.exists() for p in files.values()):
        pytest.skip("the pinned PEtab files are not in the cache (bench fetch-models)")
    for role, p in files.items():
        want = m.source["sha256"] if role == "sbml" else m.petab[role]["sha256"]
        assert fetch.sha256_file(p) == want, role
    pp = PetabProblem(files["sbml"], files["conditions"], files["measurements"],
                      files["observables"], files["parameters"])
    params, _ = pp.sensitivity_parameters()
    assert m.protocol_for("sens")["parameters"] == params
    assert m.size["conditions"] == len(pp.conditions)
    assert m.size["measurements"] == len(pp.rows)


def test_every_sens_sbml_job_selects_by_suite_name():
    problems = specs.load_all(REPO / "problems")
    from bench import cli

    pats = cli._expand_suites(["sens-sbml"], problems)
    chosen = jobs_mod.select(jobs_mod.jobs_for(problems), pats)
    assert len([j for j in chosen if j.kind == "correctness"]) == specs.SUITE_SIZE
    assert all(j.engines == "bngsim-vs-amici-fd_roadrunner" for j in chosen)
