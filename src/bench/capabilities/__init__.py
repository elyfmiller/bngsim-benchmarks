"""The registry of capabilities. Each module defines ``jobs(problem)`` and
``run(job, problem, ctx)``; a capability is usable from a spec once it is listed
here and has a protocol validator in ``bench.specs``."""

from __future__ import annotations

from . import discontinuity, dsmts, fit, nf, ode, psa, sens, sens_shard, ssa, steady

CAPABILITIES = {
    "ode": ode,
    "ssa": ssa,
    "steady_state": steady,
    "psa": psa,
    "nf": nf,
    "sens": sens,
    "sens_shard": sens_shard,
    "fit": fit,
    "dsmts": dsmts,
    "discontinuity": discontinuity,
}
