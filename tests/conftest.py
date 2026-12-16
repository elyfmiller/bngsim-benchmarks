from __future__ import annotations

import copy
import json
import re
import sys
import tomllib
import types
from pathlib import Path
from typing import NamedTuple

import numpy as np
import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]


def fake_amici_sbml_importer(monkeypatch, importer) -> None:
    """Install ``importer`` where the adapters take AMICI's SBML importer from,
    ``amici.importers.sbml.SbmlImporter`` (``amici.SbmlImporter`` is deprecated since
    AMICI 1.3.0), for a test that fakes the ``amici`` module."""
    pkg = types.ModuleType("amici.importers")
    sbml = types.ModuleType("amici.importers.sbml")
    sbml.SbmlImporter = importer
    pkg.sbml = sbml
    monkeypatch.setitem(sys.modules, "amici.importers", pkg)
    monkeypatch.setitem(sys.modules, "amici.importers.sbml", sbml)


class PinnedBuild(NamedTuple):
    """The bngsim build the repository pins, as a job run in its environment records
    it: the version pixi.toml pins, and the commit the vendored parity_core was copied
    from (src/bench/_vendor/VENDOR.json), which a bump re-vendors at that release's
    tag and so is the release's build commit (its first 12 characters, as bngsim's
    build provenance gives it). Read from the repository, so a bump needs no test
    edits."""

    version: str
    build_commit: str

    @property
    def fingerprint(self) -> dict[str, str]:
        """bngsim's part of a job's fingerprint."""
        return {"version": self.version, "build_commit": self.build_commit}

    @property
    def snapshot(self) -> str:
        """The directory a suite's snapshot of this build is published in."""
        return f"bngsim-{self.version}-{self.build_commit}"

    def later(self, *, minor: int = 0, patch: int = 0) -> str:
        """A release after the pin, counted in release numbers: ``later(patch=1)`` is
        the next patch release (0.19.0 -> 0.19.1), ``later(minor=1)`` the next minor
        one (0.20.0)."""
        assert minor >= 0 and patch >= 0 and minor + patch > 0
        major, mnr, ptc = (_release(self.version) + (0, 0))[:3]
        if minor:
            mnr, ptc = mnr + minor, 0
        return f"{major}.{mnr}.{ptc + patch}"

    def earlier(self) -> str:
        """A release before the pin: its last part that is not zero, one less
        (0.19.0 -> 0.18.0, 0.19.2 -> 0.19.1)."""
        parts = list(_release(self.version))
        i = max(i for i, n in enumerate(parts) if n)
        parts[i] -= 1
        return ".".join(map(str, parts))


def _release(version: str) -> tuple[int, ...]:
    assert re.fullmatch(r"\d+(\.\d+)*", version), f"{version!r} is not a final release"
    return tuple(int(p) for p in version.split("."))


def pinned_build(root: Path = REPO) -> PinnedBuild:
    """The bngsim build the repository at ``root`` pins (``PinnedBuild``)."""
    spec = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))[
        "pypi-dependencies"]["bngsim"]
    if isinstance(spec, dict):
        spec = spec.get("version")
    m = re.fullmatch(r"\s*==\s*(\d+(?:\.\d+)*)\s*", spec or "")
    assert m, f"pixi.toml pins bngsim {spec!r}, not one release (==X.Y.Z)"
    vendor = json.loads((root / "src/bench/_vendor/VENDOR.json").read_text(encoding="utf-8"))
    return PinnedBuild(m.group(1), vendor["commit"][:12])


BNGSIM = pinned_build()

VALID = {
    "id": "toy_model",
    "layer": "pilot",
    "title": "Toy model",
    "source": {
        "repo": "owner/models",
        "commit": "a" * 40,
        "path": "models/toy/toy.bngl",
        "sha256": "b" * 64,
        "format": "bngl",
    },
    "publications": [{"citation": "Author A (2000). A toy. J Toys 1:1.", "doi": "10.0/toy"}],
    "verification": {"kind": "pending", "evidence": "models/toy/verify.ipynb"},
    "capabilities": ["ode"],
    "protocol": {
        "ode": {
            "netgen": "generate_network({overwrite=>1})",
            "t_end": 600,
            "n_steps": 300,
            "rtol": 1.0e-8,
            "atol": 1.0e-8,
        }
    },
    "size": {"species": 9, "reactions": 14},
}


@pytest.fixture
def spec_data():
    """A fresh copy of a valid spec, to mutate one field at a time."""
    return copy.deepcopy(VALID)


@pytest.fixture
def write_spec(tmp_path):
    def _write(data, name=None, directory=None):
        d = Path(directory or tmp_path / "problems")
        d.mkdir(parents=True, exist_ok=True)
        path = d / f"{name or data['id']}.yaml"
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        return path

    return _write


VALID_TASK = {
    "id": "agent/timecourse/toy_peak",
    "category": "timecourse",
    "model": {"problem": "toy_model"},
    "forms": ["sbml", "bngl"],
    "request": "Simulate the model for 100 seconds. Report the peak of A and when it occurs.",
    "answer": [
        {"name": "peak_value", "reference": 0.0412, "rel_tol": 1.0e-3},
        {"name": "peak_time", "reference": 17.5, "abs_tol": 0.5},
    ],
    "expected_outcome": {"default": "answer"},
    "trap": "none",
    "split": "public",
}


@pytest.fixture
def task_data():
    """A fresh copy of a valid task, to mutate one field at a time."""
    return copy.deepcopy(VALID_TASK)


@pytest.fixture
def write_task(tmp_path):
    def _write(data, name=None, category=None, directory=None):
        parts = str(data.get("id", "agent/timecourse/toy_peak")).split("/")
        default = parts[1] if len(parts) == 3 else "timecourse"
        d = Path(directory or tmp_path / "tasks") / (category or default)
        d.mkdir(parents=True, exist_ok=True)
        path = d / f"{name or parts[-1]}.yaml"
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        return path

    return _write


class _FakeResult:
    """A stand-in for bngsim.Result: species (observables alike) and the diagnostics
    the harness reads."""

    def __init__(self, species, psa_runs):
        self.species = species
        self.observables = species
        self.observable_names = ["A", "B"]
        self.ssa_diagnostics = {"propensity_backend": "cc"}
        self.solver_stats = {"n_steps": 10}
        self.psa_diagnostics = psa_runs[0]
        self.psa_diagnostics_per_run = psa_runs


def _fake_squeeze(results):
    """As bngsim's Result.squeeze: the lone Result of a one-replicate run as it is
    (2-D arrays), a stack of two or more (3-D)."""
    if len(results) == 1:
        return results[0]
    return _FakeResult(np.stack([r.species for r in results]),
                       [d for r in results for d in r.psa_diagnostics_per_run])


@pytest.fixture
def fake_bngsim(monkeypatch):
    """A stand-in ``bngsim`` module (Model.from_net, Simulator.run_replicates) whose
    replicates are a function of their seeds and whose ``squeeze=True`` behaves as
    bngsim's does, so BNGsim's engine classes run without the simulator."""
    import sys
    import types

    class Model:
        @classmethod
        def from_net(cls, path):
            return cls()

        def reset(self):
            pass

    class Simulator:
        def __init__(self, model, method="ssa", poplevel=None):
            self.method, self.poplevel = method, poplevel

        def run_replicates(self, n, seed=0, squeeze=False, t_span=(0.0, 1.0), n_points=2):
            psa = {"qexc_integral": [1.0], "mbar": [2.0], "reaction_index": [1],
                   "activation_crossed": True, "speedup": 2.0}
            results = [_FakeResult(np.random.default_rng(seed + i).poisson(
                5.0, (n_points, 2)).astype(float), [dict(psa)]) for i in range(n)]
            return _fake_squeeze(results) if squeeze else results

    module = types.ModuleType("bngsim")
    module.Model, module.Simulator = Model, Simulator
    monkeypatch.setitem(sys.modules, "bngsim", module)
    return module
