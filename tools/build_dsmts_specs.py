#!/usr/bin/env python3
"""Generate the 39 DSMTS problem specs from the pinned index and manifest.

    python tools/build_dsmts_specs.py [--out problems/standards]

The specs are committed so ``bench list``, ``bench submit 'dsmts/'`` and the
cluster see them; a test regenerates them and fails on any difference, so the
membership cannot drift from the pinned corpus.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from bench import dsmts


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "problems" / "standards",
        help="where to write dsmts_NNNNN.yaml (default: problems/standards)",
    )
    args = ap.parse_args()
    paths = dsmts.generate_specs(args.out)
    print(f"wrote {len(paths)} DSMTS specs to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
