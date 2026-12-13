#!/usr/bin/env python3
"""Generate the ten fit-net problem specs and their fixed-point tables.

The jobs are curated PyBNF jobs from ``wshlavacek/BNGL-Models`` at one commit.
The model, conf and every data file are pinned by sha256; the fixed-point table
is the job's published parameter point (the model's shipped nominal, or a
curated override) plus 20 seeded draws from the conf's own bounds.

    python tools/build_fit_specs.py --check   # verify the committed files
    python tools/build_fit_specs.py           # rewrite them
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
BNGL_MODELS = Path(os.environ.get("BNGL_MODELS", Path.home() / "BNGL-Models"))
COMMIT = "e1ea38cf2f14aad7d770188a142118ab61c02ace"
PROBLEMS = ROOT / "problems"
POINTS = PROBLEMS / "points"

# id, job directory, conf, model, title, citation, doi, verification evidence,
# species, reactions, free parameters, scored points.
JOBS = [
    dict(id="fit_igf1r_erickson2019", job="Erickson-2019/igf1r", conf="igf1r.conf",
         model="igf1r.bngl", title="Erickson 2019 IGF1R binding fit",
         citation="Erickson KE et al. (2019). Modeling cell line-specific recruitment of "
                  "signaling proteins to the insulin-like growth factor 1 receptor. "
                  "PLoS Comput Biol 15:e1006706.", doi="10.1371/journal.pcbi.1006706",
         evidence="pybnf-jobs/Erickson-2019/igf1r/VALIDATION.md",
         species=27, reactions=96, free=7, data=38),
    dict(id="fit_nfkb_reduced_onoff_jaruszewiczblonska2023",
         job="Jaruszewicz-Blonska-2023/reduced_onoff", conf="reduced_onoff.conf",
         model="reduced_onoff.bngl", title="Jaruszewicz-Blonska 2023 reduced NF-kB fit",
         citation="Jaruszewicz-Blonska J, Kosiuk I, Prus W, Lipniacki T (2023). A plausible "
                  "identifiable model of the canonical NF-kB signaling pathway. "
                  "PLoS ONE 18:e0286416.", doi="10.1371/journal.pone.0286416",
         evidence="pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/VALIDATION.md",
         species=7, reactions=15, free=13, data=50),
    dict(id="fit_p38atf2_binding_kirsch2020", job="Kirsch-2020/p38atf2_binding",
         conf="p38atf2_binding.conf", model="p38atf2_binding.bngl",
         title="Kirsch 2020 p38-ATF2 binding fit",
         citation="Kirsch K et al. (2020). Co-regulation of the transcription controlling "
                  "ATF2 phosphoswitch by JNK and p38. Nat Commun 11:5769.",
         doi="10.1038/s41467-020-19582-3",
         evidence="pybnf-jobs/Kirsch-2020/p38atf2_binding/VALIDATION.md",
         species=48, reactions=152, free=4, data=19),
    dict(id="fit_ppatf2_phospho_kirsch2020", job="Kirsch-2020/ppatf2_phospho",
         conf="ppatf2_phospho.conf", model="ppatf2_phospho.bngl",
         title="Kirsch 2020 pp-ATF2 phosphorylation fit",
         citation="Kirsch K et al. (2020). Co-regulation of the transcription controlling "
                  "ATF2 phosphoswitch by JNK and p38. Nat Commun 11:5769.",
         doi="10.1038/s41467-020-19582-3",
         evidence="pybnf-jobs/Kirsch-2020/p38atf2_binding/VALIDATION.md",
         species=48, reactions=152, free=1, data=8),
    dict(id="fit_nyc_multiphase_lin2021", job="Lin-2021/nyc_multiphase",
         conf="nyc_multiphase.conf", model="nyc_multiphase.bngl",
         title="Lin 2021 New York City multiphase epidemic fit",
         citation="Lin YT et al. (2021). Daily Forecasting of Regional Epidemics of "
                  "Coronavirus Disease with Bayesian Uncertainty Quantification, United "
                  "States. Emerg Infect Dis 27:767-778.", doi="10.3201/eid2703.203364",
         evidence="pybnf-jobs/Lin-2021/nyc_multiphase/VALIDATION.md",
         species=35, reactions=61, free=10, data=171,
         # Full-bound draws put beta far above its fitted value, where the
         # two-phase rate law is stiff at its switch times and BNG2.pl and
         # bngsim solve measurably different trajectories (a pilot saw up to
         # 7% objective disagreement). The fixed points are local to the
         # published MAP; the end-to-end fit still searches the full bounds.
         local_sampling=True),
    dict(id="fit_egfr_simpull_salazarcavazos2019",
         job="Salazar-Cavazos-2019/egfr_simpull", conf="egfr_simpull.conf",
         model="egfr_simpull.bngl", title="Salazar-Cavazos 2019 EGFR SiMPull fit",
         citation="Salazar-Cavazos ML et al. (2019). EGFR single-molecule pull-down "
                  "signaling fit.", doi="",
         evidence="pybnf-jobs/Salazar-Cavazos-2019/egfr_simpull/VALIDATION.md",
         species=75, reactions=618, free=6, data=18),
    dict(id="fit_tumor_growth_zhang2023", job="Zhang-2023/tumor_growth",
         conf="tumor_growth.conf", model="tumor_growth.bngl",
         title="Zhang 2023 angiogenesis-driven tumor growth fit",
         citation="Zhang Y, Popel AS, Bazzazi H (2023). Combining multikinase tyrosine "
                  "kinase inhibitors targeting the vascular endothelial growth factor and "
                  "cluster of differentiation 47 signaling pathways. ACS Pharmacol Transl "
                  "Sci 6:710-726.", doi="10.1021/acsptsci.3c00008",
         evidence="pybnf-jobs/Zhang-2023/tumor_growth/VALIDATION.md",
         species=3, reactions=2, free=6, data=34),
    dict(id="fit_cstar_trka_rukhlenko2022", job="Rukhlenko-2022/cstar_trka",
         conf="cstar_trka.conf", model="cstar_trka.bngl",
         title="Rukhlenko 2022 cSTAR TrkA/NGF fit",
         citation="Rukhlenko OS et al. (2022). Control of cell state transitions. "
                  "Nature 609:975-985.", doi="10.1038/s41586-022-05194-y",
         evidence="pybnf-jobs/Rukhlenko-2022/cstar_trka/VALIDATION.md",
         species=82, reactions=405, free=8, data=21),
    dict(id="fit_cstar_trkb_rukhlenko2022", job="Rukhlenko-2022/cstar_trkb",
         conf="cstar_trkb.conf", model="cstar_trkb.bngl",
         title="Rukhlenko 2022 cSTAR TrkB/BDNF fit",
         citation="Rukhlenko OS et al. (2022). Control of cell state transitions. "
                  "Nature 609:975-985.", doi="10.1038/s41586-022-05194-y",
         evidence="pybnf-jobs/Rukhlenko-2022/cstar_trkb/VALIDATION.md",
         species=114, reactions=645, free=8, data=21),
    dict(id="fit_cstar_skmel133_rukhlenko2022", job="Rukhlenko-2022/cstar_skmel133",
         conf="cstar_skmel133.conf", model="cstar_skmel133.bngl",
         title="Rukhlenko 2022 cSTAR SKMEL-133 inhibitor-panel fit",
         citation="Rukhlenko OS et al. (2022). Control of cell state transitions. "
                  "Nature 609:975-985.", doi="10.1038/s41586-022-05194-y",
         evidence="pybnf-jobs/Rukhlenko-2022/cstar_skmel133/VALIDATION.md",
         species=44, reactions=56, free=8, data=36),
]

# The published point where the job's own model is not the published fit.
OVERRIDES = {
    # Erickson Table 1, as in the curated core model (the PyBNF job ships the
    # Kiselyov pre-fit point).
    "fit_igf1r_erickson2019": {
        "model": "models/igf1r_ligand_binding_erickson2019/"
                 "igf1r_ligand_binding_erickson2019.bngl",
        "source": "Erickson et al. (2019) Table 1, via the curated core model",
        "values": {},
    },
    # Zhang's validation fit (File S4 and Table S1 are inconsistent; see
    # VALIDATION.md). kkill has no published value and is fitted here.
    "fit_tumor_growth_zhang2023": {
        "source": "Zhang-2023/tumor_growth/VALIDATION.md validation fit",
        "values": {
            "w_OR": 0.3423, "kTD": 30.505, "EC50TD": 0.5733, "kg": 0.1388,
            "klinear": 8.944, "kkill": 0.02641}},
    # The negative-binomial dispersion is a conf nuisance parameter, not a
    # model parameter; the authors' MAP is r = 10.27.
    "fit_nyc_multiphase_lin2021": {
        "source": "the job's shipped model nominals; r_disp = 10.27 (authors' MAP)",
        "values": {"r_disp": 10.27}},
}


def _git_show(path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(BNGL_MODELS), "show",
                                    f"{COMMIT}:{path}"], stderr=subprocess.DEVNULL)


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _strip(line: str) -> str:
    return line.split("#", 1)[0].strip()


def parse_conf(text: str) -> dict:
    out = {"variables": [], "data": [], "model": None, "budget": {}}
    for raw in text.splitlines():
        line = _strip(raw)
        if not line:
            continue
        m = re.match(r"model\s*:\s*([^\s,]+)", line)
        if m:
            out["model"] = m.group(1)
        m = re.search(r"data:\s*([^\s,]+)", line)
        if m:
            out["data"].append(m.group(1))
        m = re.match(r"(loguniform_var|uniform_var|normal_var)\s*=\s*(\S+)\s+(\S+)\s+(\S+)$",
                     line)
        if m:
            out["variables"].append({"kind": m.group(1), "name": m.group(2),
                                     "lo": float(m.group(3)), "hi": float(m.group(4))})
        for key in ("job_type", "objective", "normalization"):
            m = re.match(rf"{key}\s*=\s*(\S+)", line)
            if m:
                out[key] = m.group(1)
        for key in ("max_iterations", "population_size", "refine",
                    "simplex_max_iterations", "random_seed", "parallel_count"):
            m = re.match(rf"{key}\s*=\s*(\d+)", line)
            if m:
                out["budget"][key] = int(m.group(1))
    return out


def parse_nominals(text: str) -> dict[str, float]:
    """The model's parameter block, resolving simple derived expressions."""
    match = re.search(r"begin parameters(.*?)end parameters", text, re.S)
    if not match:
        return {}
    out: dict[str, float] = {}
    for raw in match.group(1).splitlines():
        line = _strip(raw)
        if not line:
            continue
        line = re.sub(r"^\d+\s+", "", line)
        m = re.match(r"^([A-Za-z_]\w*)\s*=?\s*(.+)$", line)
        if not m:
            continue
        name, expr = m.group(1), m.group(2).strip()
        try:
            out[name] = float(expr)
            continue
        except ValueError:
            pass
        try:
            scope = {k: v for k, v in vars(math).items() if not k.startswith("_")}
            scope.update(out)
            out[name] = float(eval(expr.replace("^", "**"),  # noqa: S307
                                   {"__builtins__": {}}, scope))
        except Exception:  # noqa: BLE001 - an unresolvable expression is not a nominal
            continue
    return out


def _points_for(job: dict, conf: dict, nominals: dict[str, float]) -> dict:
    override = OVERRIDES.get(job["id"], {})
    values = dict(nominals)
    if override.get("model"):
        values.update(parse_nominals(_git_show(override["model"]).decode()))
    values.update(override.get("values") or {})
    names = [v["name"] for v in conf["variables"]]
    missing = [n for n in names if n not in values]
    if missing:
        raise RuntimeError(f"{job['id']}: no published value for {missing}")
    published = [float(values[n]) for n in names]
    rng = np.random.default_rng(0)
    points = [{"id": "published", "values": published,
               "source": override.get("source") or override.get("model")
                         or "the job's shipped model nominals"}]
    local = bool(job.get("local_sampling"))
    for i in range(20):
        row = []
        if local:
            # A fixed-point probe of the neighborhood of the published fit.
            factors = np.exp(rng.uniform(math.log(0.8), math.log(1.2),
                                         size=len(names)))
            for var, factor in zip(conf["variables"], factors):
                value = float(published[names.index(var["name"])] * factor)
                row.append(min(max(value, var["lo"]), var["hi"]))
            points.append({"id": f"sample_{i + 1:02d}", "values": row})
            continue
        for var in conf["variables"]:
            lo, hi = var["lo"], var["hi"]
            if var["kind"] == "loguniform_var" and lo > 0 and hi > 0:
                value = 10 ** rng.uniform(math.log10(lo), math.log10(hi))
            elif var["kind"] == "normal_var":
                value = rng.normal(lo, hi)
            else:
                value = rng.uniform(lo, hi)
            row.append(float(value))
        points.append({"id": f"sample_{i + 1:02d}", "values": row})
    sampling = {"seed": 0, "n": 20,
                "rule": "log-uniform for loguniform_var, uniform for uniform_var",
                "published": points[0]["source"]}
    if local:
        sampling["rule"] = ("multiplicative factors uniform in [0.8, 1.2] around "
                            "the published point, clipped to the conf bounds")
        sampling["reason"] = ("full-bound draws cross stiff phase-switch regimes "
                              "where BNG2.pl and bngsim disagree")
    return {"parameters": names, "points": points, "sampling": sampling}


def build(write: bool = True) -> list[str]:
    changed = []
    POINTS.mkdir(parents=True, exist_ok=True)
    for position, job in enumerate(JOBS, 1):
        base = f"pybnf-jobs/{job['job']}"
        conf_text = _git_show(f"{base}/{job['conf']}").decode()
        conf = parse_conf(conf_text)
        if conf["model"] != job["model"]:
            raise RuntimeError(f"{job['id']}: conf model {conf['model']} != {job['model']}")
        files = {job["conf"]: _sha(_git_show(f"{base}/{job['conf']}"))}
        for name in [job["model"], *conf["data"]]:
            files[name] = _sha(_git_show(f"{base}/{name}"))
        model_text = _git_show(f"{base}/{job['model']}").decode()
        nominals = parse_nominals(model_text)
        points = _points_for(job, conf, nominals)
        points_path = POINTS / f"{job['id']}.json"
        points_text = json.dumps(points, indent=1) + "\n"
        if write:
            points_path.write_text(points_text, encoding="utf-8")
        elif not points_path.exists() or points_path.read_text() != points_text:
            changed.append(str(points_path.relative_to(ROOT)))
        points_sha = _sha(points_text.encode())
        expected = {}
        nominal_path = f"{base}/nominal_check.json"
        try:
            nominal = json.loads(_git_show(nominal_path))
        except subprocess.CalledProcessError:
            nominal = None
        if nominal and job["id"] != "fit_igf1r_erickson2019":
            expected = {"j_paper": nominal.get("J_paper"),
                        "reduced_objective": nominal.get("reduced_objective"),
                        "source": nominal_path}
        budget = {k: conf["budget"][k] for k in
                  ("max_iterations", "population_size", "refine",
                   "simplex_max_iterations") if k in conf["budget"]}
        spec = {
            "id": job["id"],
            "layer": "application",
            "title": job["title"],
            "source": {"repo": "wshlavacek/BNGL-Models", "commit": COMMIT,
                       "path": f"{base}/{job['model']}",
                       "sha256": files[job["model"]], "format": "bngl"},
            "publications": [{"citation": job["citation"],
                              **({"doi": job["doi"]} if job["doi"] else {})}],
            "verification": {"kind": "author_file", "evidence": job["evidence"]},
            "capabilities": ["fit"],
            "protocol": {"fit": {
                "job": base, "conf": job["conf"], "model": job["model"],
                "files": files,
                "points": {"path": f"points/{job['id']}.json", "sha256": points_sha},
                "optimizer": conf.get("job_type", "de"),
                "budget": budget,
                "parallel_count": 4,
                "seed": 1,
                "fixed_iterations": True,
                **({"expected": expected} if expected else {}),
            }},
            "size": {"species": job["species"], "reactions": job["reactions"],
                     "free_parameters": job["free"], "data_points": job["data"]},
            "suites": {"fit-net": position},
        }
        path = PROBLEMS / "application" / f"{job['id']}.yaml"
        text = yaml.safe_dump(spec, sort_keys=False, width=100)
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        elif not path.exists() or path.read_text() != text:
            changed.append(str(path.relative_to(ROOT)))
    return changed


def main() -> int:
    global BNGL_MODELS
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="verify without writing")
    ap.add_argument("--bngl-models", type=Path, default=BNGL_MODELS,
                    help="the BNGL-Models checkout (default: $BNGL_MODELS or "
                         "~/BNGL-Models)")
    args = ap.parse_args()
    BNGL_MODELS = args.bngl_models
    changed = build(write=not args.check)
    if args.check:
        if changed:
            print("out of date:")
            for path in changed:
                print(f"  {path}")
            return 1
        print(f"up to date: {len(JOBS)} fit specs and point tables")
        return 0
    print(f"wrote {len(JOBS)} fit specs and point tables")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())