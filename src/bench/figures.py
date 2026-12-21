"""The front page's summary figure, as plain SVG: BNGsim's speedup over each simulator.

A forest plot: one row per suite and reference simulator, each model a dot at its
ratio (the other simulator's time over BNGsim's) on a logarithmic axis, a line from the
lowest to the highest, and a mark at the median; to the right of the 1× line, BNGsim
was faster. One panel per cost (``present.MEASURES``), on one shared axis. The sweeps
follow, each as its median and the 10th to 90th percentile of hundreds of models.

It is written by hand rather than with matplotlib so that it is small, has the same
look in the Markdown page and the HTML report, and carries a tooltip (``<title>``) on
every mark: the model, both times and the ratio. It is a function of the published data
alone, like every generated file (tests/test_summary.py regenerates it).
"""

from __future__ import annotations

import math
from html import escape

from . import present as P

FONT = 'system-ui, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif'
# The reference palette's ink, chrome and diverging pair (light, dark), by role.
STYLE = """
.bg{fill:#fcfcfb}.ink{fill:#0b0b0b}.ink2{fill:#52514e}.mute{fill:#898781}
.grid{stroke:#e1e0d9}.axis{stroke:#c3c2b7}.one{stroke:#52514e}.band{fill:#f3f2ee}
.dot{fill:#52514e;fill-opacity:.55}.range{stroke:#898781}
.fast{fill:#2a78d6}.slow{fill:#e34948}.same{fill:#52514e}
@media (prefers-color-scheme: dark){
.bg{fill:#1a1a19}.ink{fill:#f0efec}.ink2{fill:#c3c2b7}.grid{stroke:#2c2c2a}
.axis{stroke:#383835}.one{stroke:#c3c2b7}.band{fill:#232322}.dot{fill:#c3c2b7}
.fast{fill:#3987e5}.slow{fill:#e66767}.same{fill:#c3c2b7}}
"""
SUPER = {k: "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)] if d.isdigit() else "⁻" for d in str(k))
         for k in range(-9, 10)}
FILL = {"fast": "#2a78d6", "slow": "#e34948", "same": "#52514e"}
ROW, HEAD, PANEL, GAP, VALUE = 15, 22, 300, 46, 44


def _f(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def _label_width(texts: list[str]) -> float:
    # About 6 px a character at 11 px: generous, since a browser's font may be wider.
    return 12 + 6.1 * max((len(t) for t in texts), default=10)


def _domain(values: list[float]) -> tuple[int, int]:
    lo = math.floor(math.log10(min(values))) if values else -1
    hi = math.ceil(math.log10(max(values))) if values else 1
    return min(lo, -1), max(hi, 1)


def _kind(median: float | None) -> str:
    word = P.direction(median)
    return {"faster": "fast", "slower": "slow"}.get(word, "same")


def forest(groups: list[P.Group], sweeps: list[P.SweepComparison],
           base: str = P.BNGSIM) -> str:
    """The figure as SVG text, every ratio over ``base``'s time (BNGsim's by default);
    empty where there is nothing to compare."""
    groups = [g for g in groups if base in g.participants]
    sweeps = [c for c in (x.against(base) for x in sweeps) if c is not None]
    who = P.NAMES.get(base, base)
    measures = [m for m in P.MEASURES if any(m in g.measures for g in groups)] or [P.REPEAT]
    rows = []  # (label, count, {measure: Summary}, group, column)
    for g in groups:
        for c in g.participants:
            if c == base:
                continue
            per = {m: g.summary(m, c, base) for m in measures if m in g.measures}
            if any(s.n for s in per.values()):
                s = next(x for x in per.values() if x.n)
                total = s.n + sum(s.missing.values()) + sum(s.bngsim_missing.values())
                rows.append((f"{g.title}{P._qualifier(g)} · {g.label(c)}",
                             f"{s.n}/{total}" if total != s.n else f"{s.n}", per, g, c))
    if not rows and not sweeps:
        return ""
    values = [r for _, _, per, _, _ in rows for s in per.values() for r in s.ratios]
    values += [v for c in sweeps for v in (c.p10, c.p90) if v]
    lo, hi = _domain(values)
    labels = [r[0] for r in rows] + [f"{c.sweep} · {P.NAMES[c.column]}" for c in sweeps]
    lw = _label_width(labels) + 34
    width = lw + len(measures) * (PANEL + VALUE) + (len(measures) - 1) * GAP + 10
    top = 58
    height = top + ROW * len(rows) + (HEAD + ROW * len(sweeps) if sweeps else 0) + 34

    def x_of(panel: int, r: float) -> float:
        left = lw + panel * (PANEL + VALUE + GAP)
        return left + (math.log10(r) - lo) / (hi - lo) * PANEL

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_f(width)} {_f(height)}" '
           f'width="{_f(width)}" height="{_f(height)}" font-family=\'{FONT}\' font-size="11" '
           f'role="img" aria-labelledby="t-{base} d-{base}">',
           f"<title id=\"t-{base}\">{escape(who)}'s speedup over each simulator, model by model"
           "</title>",
           f"<desc id=\"d-{base}\">Each row compares {escape(who)} with one simulator in one suite. Each "
           f"dot is a case at the other simulator's time divided by {escape(who)}'s, on a "
           f"log scale; the mark is the median; right of the 1× line, {escape(who)} was "
           "faster.</desc>",
           f"<style>{STYLE.strip()}</style>",
           f'<rect class="bg" fill="#fcfcfb" width="{_f(width)}" height="{_f(height)}"/>']
    y_end = height - 30
    for p, m in enumerate(measures):
        x0, x1 = x_of(p, 10.0 ** lo), x_of(p, 10.0 ** hi)
        title = P.MEASURES[m][0]
        out.append(f'<text class="ink" fill="#0b0b0b" x="{_f((x0 + x1) / 2)}" y="16" text-anchor="middle" '
                   f'font-weight="600" font-size="12">{escape(title)}</text>')
        one = x_of(p, 1.0)
        out.append(f'<text class="ink2" fill="#52514e" x="{_f(one - 6)}" y="34" text-anchor="end">'
                   f'← {escape(who)} slower</text>')
        out.append(f'<text class="ink2" fill="#52514e" x="{_f(one + 6)}" y="34">'
                   f'{escape(who)} faster →</text>')
        for k in range(lo, hi + 1):
            x = x_of(p, 10.0 ** k)
            cls = "one" if k == 0 else "grid"
            dash = ' stroke-dasharray="3 2"' if k == 0 else ""
            out.append(f'<line class="{cls}" stroke="{"#52514e" if k == 0 else "#e1e0d9"}" x1="{_f(x)}" x2="{_f(x)}" y1="{top - 8}" '
                       f'y2="{_f(y_end)}" stroke-width="{1 if k == 0 else 0.7}"{dash}/>')
            tick = f"{10.0 ** k:g}×" if -3 < k < 3 else f"10{SUPER[k]}×"
            out.append(f'<text class="mute" fill="#898781" x="{_f(x)}" y="{_f(y_end + 13)}" '
                       f'text-anchor="middle">{tick}</text>')
        out.append(f'<line class="axis" stroke="#c3c2b7" x1="{_f(x0)}" x2="{_f(x1)}" y1="{_f(y_end)}" '
                   f'y2="{_f(y_end)}" stroke-width="1"/>')
    out.append(f'<text class="mute" fill="#898781" x="{_f(lw + (len(measures) * (PANEL + VALUE + GAP) - GAP - VALUE) / 2)}" '
               f'y="{_f(height - 4)}" text-anchor="middle">other simulator\'s time ÷ '
               f"{escape(who)}'s time (log scale)</text>")
    y = top
    last_suite = None
    band = False
    for label, count, per, g, c in rows:
        if g.suite != last_suite:
            band = not band
            last_suite = g.suite
        if band:
            out.append(f'<rect class="band" fill="#f3f2ee" x="0" y="{_f(y)}" width="{_f(width)}" '
                       f'height="{ROW}"/>')
        cy = y + ROW / 2
        out.append(f'<text class="ink" fill="#0b0b0b" x="{_f(lw - 40)}" y="{_f(cy + 4)}" '
                   f'text-anchor="end">{escape(label)}</text>')
        out.append(f'<text class="mute" fill="#898781" x="{_f(lw - 8)}" y="{_f(cy + 4)}" text-anchor="end">'
                   f'<title>models compared, of those both simulators ran</title>'
                   f'{escape(count)}</text>')
        for p, m in enumerate(measures):
            s = per.get(m)
            if not s or not s.n:
                continue
            xa, xb = x_of(p, s.low), x_of(p, s.high)
            out.append(f'<line class="range" stroke="#898781" x1="{_f(xa)}" x2="{_f(xb)}" '
                       f'y1="{_f(cy)}" y2="{_f(cy)}" stroke-width="1.5"/>')
            for name, r in zip(s.names, s.ratios):
                out.append(f'<circle class="dot" fill="#52514e" cx="{_f(x_of(p, r))}" cy="{_f(cy)}" r="2.6">'
                           f"<title>{escape(name)}: {P.ratio(r)}</title></circle>")
            xm = x_of(p, s.median)
            tip = (f"{g.title}, {g.label(c)} against {g.label(base)}, "
                   f"{P.MEASURES[m][0].lower()}: "
                   f"median "
                   f"{P.ratio(s.median)} over {s.n} cases, lowest {P.ratio(s.low)}, highest "
                   f"{P.ratio(s.high)}; {who} faster on {s.faster} of {s.n}"
                   + (f"; {P.missing_text(s.missing)}" if s.missing else ""))
            out.append(f'<path class="{_kind(s.median)}" fill="{FILL[_kind(s.median)]}" d="M{_f(xm)} {_f(cy - 5.5)}l4 5.5l-4 '
                       f'5.5l-4 -5.5z"><title>{escape(tip)}</title></path>')
            out.append(f'<text class="ink2" fill="#52514e" x="{_f(x_of(p, 10.0 ** hi) + 6)}" '
                       f'y="{_f(cy + 4)}">{P.ratio(s.median)}</text>')
        y += ROW
    if sweeps:
        out.append(f'<text class="ink" fill="#0b0b0b" x="8" y="{_f(y + 15)}" font-weight="600">'
                   "Sweeps: hundreds of models each; the line spans the 10th to 90th "
                   "percentile</text>")
        y += HEAD
        for c in sweeps:
            cy = y + ROW / 2
            out.append(f'<text class="ink" fill="#0b0b0b" x="{_f(lw - 40)}" y="{_f(cy + 4)}" '
                       f'text-anchor="end">{escape(c.sweep)} · {P.NAMES[c.column]}</text>')
            out.append(f'<text class="mute" fill="#898781" x="{_f(lw - 8)}" y="{_f(cy + 4)}" '
                       f'text-anchor="end">{c.n}</text>')
            xa, xb, xm = x_of(0, c.p10), x_of(0, c.p90), x_of(0, c.median)
            tip = (f"{c.sweep}, {c.what}: median {P.ratio(c.median)} over {c.n} models; "
                   f"10th percentile {P.ratio(c.p10)}, 90th {P.ratio(c.p90)}; {who} faster "
                   f"on {c.faster} of {c.n}")
            out.append(f'<line class="range" stroke="#898781" x1="{_f(xa)}" x2="{_f(xb)}" '
                       f'y1="{_f(cy)}" y2="{_f(cy)}" stroke-width="3"/>')
            out.append(f'<path class="{_kind(c.median)}" fill="{FILL[_kind(c.median)]}" d="M{_f(xm)} {_f(cy - 5.5)}l4 5.5l-4 '
                       f'5.5l-4 -5.5z"><title>{escape(tip)}</title></path>')
            out.append(f'<text class="ink2" fill="#52514e" x="{_f(x_of(0, 10.0 ** hi) + 6)}" '
                       f'y="{_f(cy + 4)}">{P.ratio(c.median)}</text>')
            y += ROW
    out.append("</svg>")
    return "\n".join(out) + "\n"
