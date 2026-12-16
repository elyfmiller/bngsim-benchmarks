"""The seven AMICI pregenerated forward-sensitivity fixtures.

The models live in ``amici.testing.models`` and back AMICI's own regression
suite. Rather than restate their definitions, this module runs AMICI's import
functions and intercepts the SBML on its way into the compiler. BNGsim is then
handed the exact document AMICI compiles, so a disagreement is a solver
disagreement, not a transcription difference.

``amici.testing`` cannot be imported normally (its package ``__init__`` pulls
pytest), so ``models.py`` is loaded directly by path. The fixture source is
pinned by the AMICI build's commit and the file's sha256, and the generated
SBML is cached and hashed by ``bench sens-conformance prepare``.
"""

from __future__ import annotations

import hashlib
import importlib.util
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path

import libsbml

# Compilation is excluded from every reported time, so use the node for it.
os.environ.setdefault("AMICI_PARALLEL_COMPILE", str(max(1, (os.cpu_count() or 2) - 1)))

# AMICI's own test models, as the pinned release installs them: v1.3.0's tag. (Before
# 1.3.0 the environment pinned a fork, wshlavacek/AMICI f9f0dfe3, whose copy of this
# file differs from 1.3.0's in its import lines only: the models are the same.)
FIXTURE_SOURCE = {
    "repo": "AMICI-dev/AMICI",
    "commit": "5dd7069c62d4550e5da9c95b04e95122780edf97",
    "path": "python/sdist/amici/testing/models.py",
    "sha256": "e3368a73f660ee27b246bc990b18d91aa00ede1f892961e56f164eb2644b557b",
}


@dataclass
class Fixture:
    id: str
    feature: str
    importer: str
    t_end: float
    module: str = ""
    n_points: int = 100
    notes: str = ""
    # Parameters AMICI declares fixed at import; the rest of its free ids are
    # the sensitivity set. Recorded for the manifest, checked at run time.
    fixed: list[str] = field(default_factory=list)
    free: list[str] | None = None


FIXTURES: list[Fixture] = [
    Fixture("dirac", "Discontinuous/Dirac forcing", "import_model_dirac", t_end=3.0,
            module="model_dirac_py", free=["p1", "p2", "p3", "p4"]),
    Fixture("events", "Event-time and event-jump sensitivities", "import_model_events",
            t_end=10.0, module="model_events_py", fixed=["k1", "k2", "k3", "k4"],
            free=["p1", "p2", "p3", "p4"]),
    Fixture("jakstat_adjoint", "Published signaling-model regression",
            "import_model_jakstat", t_end=60.0, module="model_jakstat_adjoint_py",
            fixed=["Omega_cyt", "Omega_nuc"]),
    Fixture("nested_events", "Nested and simultaneous events",
            "import_model_nested_events", t_end=20.0, module="model_nested_events_py",
            free=["V_0", "V_0_inject", "t_0", "rho_V", "delta_V"]),
    Fixture("neuron", "Nonlinear excitable dynamics", "import_model_neuron", t_end=98.92,
            module="model_neuron_py", fixed=["v0", "I0"], free=["a", "b", "c", "d"]),
    Fixture("robertson", "Canonical stiff chemical kinetics", "import_model_robertson",
            t_end=4.0e6, module="model_robertson_py", fixed=["k1"],
            free=["p1", "p2", "p3"]),
    Fixture("steadystate", "Steady-state and steady-state sensitivity modes",
            "import_model_steadystate", t_end=100.0, module="model_steadystate_py",
            fixed=["k1", "k2", "k3", "k4"], free=["p1", "p2", "p3", "p4", "p5"]),
]
FIXTURES_BY_ID = {f.id: f for f in FIXTURES}


def _load_amici_testing_models():
    import amici

    path = Path(amici.__file__).parent / "testing" / "models.py"
    spec = importlib.util.spec_from_file_location("bench_amici_testing_models", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class _Captured(Exception):
    pass


def _capture_with(models, fixture: Fixture) -> dict:
    """Run the importer with spies that stop at the compiler's door."""
    captured: dict = {}

    def spy_antimony2amici(ant_str, *args, **kwargs):
        captured["sbml_str"] = models.antimony2sbml(ant_str)
        raise _Captured

    def spy_create_amici_model(sbml_model, *args, **kwargs):
        captured["sbml_str"] = libsbml.writeSBMLToString(sbml_model.getSBMLDocument())
        raise _Captured

    def spy_sbml_importer(sbml_model, *args, **kwargs):
        captured["sbml_str"] = libsbml.writeSBMLToString(sbml_model.getSBMLDocument())
        raise _Captured

    real = (models.antimony2amici, models.create_amici_model, models.SbmlImporter)
    models.antimony2amici = spy_antimony2amici
    models.create_amici_model = spy_create_amici_model
    models.SbmlImporter = spy_sbml_importer
    try:
        getattr(models, fixture.importer)(output_dir=Path("."))
    except _Captured:
        pass
    finally:
        models.antimony2amici, models.create_amici_model, models.SbmlImporter = real
    if "sbml_str" not in captured:
        raise RuntimeError(f"{fixture.id}: no SBML captured; AMICI's import route changed")
    return captured


def capture(fixture: Fixture) -> str:
    """The exact SBML AMICI's importer would compile, without compiling it."""
    return _capture_with(_load_amici_testing_models(), fixture)["sbml_str"]


def _compile_with(models, fixture: Fixture, output_dir: Path) -> dict:
    """Run the importer for real, capturing the SBML as it compiles."""
    captured: dict = {}
    real_antimony2amici = models.antimony2amici
    real_create_amici_model = models.create_amici_model
    real_sbml_importer = models.SbmlImporter

    def spy_antimony2amici(ant_str, *args, **kwargs):
        captured["sbml_str"] = models.antimony2sbml(ant_str)
        return real_antimony2amici(ant_str, *args, **kwargs)

    def spy_create_amici_model(sbml_model, *args, **kwargs):
        captured["sbml_str"] = libsbml.writeSBMLToString(sbml_model.getSBMLDocument())
        return real_create_amici_model(sbml_model, *args, **kwargs)

    def spy_sbml_importer(sbml_model, *args, **kwargs):
        captured["sbml_str"] = libsbml.writeSBMLToString(sbml_model.getSBMLDocument())
        return real_sbml_importer(sbml_model, *args, **kwargs)

    models.antimony2amici = spy_antimony2amici
    models.create_amici_model = spy_create_amici_model
    models.SbmlImporter = spy_sbml_importer
    try:
        model = getattr(models, fixture.importer)(output_dir=output_dir)
    finally:
        models.antimony2amici = real_antimony2amici
        models.create_amici_model = real_create_amici_model
        models.SbmlImporter = real_sbml_importer
    if "sbml_str" not in captured:
        raise RuntimeError(f"{fixture.id}: no SBML captured; AMICI's import route changed")
    return {"model": model, "sbml_str": captured["sbml_str"]}


def compile(fixture: Fixture, output_dir: Path, sbml_dir: Path,
            *, load_model: bool = True) -> dict:
    """Compile AMICI's own model for ``fixture`` and cache its SBML.

    ``load_model`` is for the caller's convenience; the importer compiles either
    way. Returns ``{"model", "sbml_path"}`` (``model`` is None when
    ``load_model`` is false).
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    sbml_dir.mkdir(parents=True, exist_ok=True)
    models = _load_amici_testing_models()
    built = _compile_with(models, fixture, output_dir)
    sbml_path = sbml_dir / f"{fixture.id}.xml"
    text = built["sbml_str"]
    if sbml_path.exists() and sbml_path.read_text(encoding="utf-8") != text:
        raise RuntimeError(
            f"{fixture.id}: AMICI's importer produced different SBML than the "
            "prepared file; run `bench sens-conformance prepare` again")
    sbml_path.write_text(text, encoding="utf-8")
    return {"model": built["model"] if load_model else None, "sbml_path": sbml_path}


def source_info() -> dict:
    """The installed AMICI fixture source, its hash, and its identity."""
    import amici

    from .. import env

    path = Path(amici.__file__).parent / "testing" / "models.py"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return {**FIXTURE_SOURCE, "installed_path": str(path), "installed_sha256": digest,
            "identity": env.amici_identity()}


__all__ = ["Fixture", "FIXTURES", "FIXTURES_BY_ID", "FIXTURE_SOURCE", "capture",
           "compile", "source_info"]