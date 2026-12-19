#!/usr/bin/env python3
"""Generate the 102 discontinuity problem specs from the vendored suite.

    python tools/build_discontinuity_specs.py [--out problems/standards]

The specs are committed so ``bench list``, ``bench submit 'discontinuity/'``
and the cluster see them; a test regenerates them and fails on any difference,
so the membership cannot drift from the vendored suite.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from bench.discontinuity.specs import generate_specs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "problems" / "standards",
        help="where to write discontinuity_<case>.yaml (default: problems/standards)",
    )
    args = ap.parse_args()
    paths = generate_specs(args.out)
    print(f"wrote {len(paths)} discontinuity specs to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())