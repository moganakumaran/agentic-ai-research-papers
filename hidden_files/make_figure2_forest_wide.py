#!/usr/bin/env python3
"""Figure 2 (forest plot) for Paper #1 — wide-and-short regeneration (2026-11-30).

Re-layout of hidden_files/make_figure2_forest_a16.py for the PVLDB build: the
tall single-column plot (8.6 x 12.14 in) rendered at only ~2.33 in wide under
the tex height cap, making its type illegible (~2.5 pt). This version draws the
same 19 contrasts in the same 5 panels on a 7.0 x 3.88 in canvas (aspect
1.80:1), designed to be placed at width=\\textwidth with no height cap, with
fonts set in absolute points for the 7 in canvas (headers 8 pt bold, row
labels 7.5 pt, value annotations and axis ticks 7 pt).

Layout: two panel columns in the original reading order (down column 1, then
column 2); the sixth cell carries the legend. All panels share one x scale.
The x range is tightened from (-24, +27) to (-20, +25): every whisker
(-11.3 ... +18.9) and the +12 GO line remain inside with margin.

DATA ARE IDENTICAL to make_figure2_forest_a16.py (Amendment A16 values from
a16_sqlonly_results.json / a16_analysis_drift.json); only the presentation
changes:
- Arm descriptors that were repeated in row labels (fingerprinted memory,
  generic memory, generate-and-select, failure memory) move to the legend;
  drift-variant suffixes stay in the drift panel's row labels (shortened:
  live / stale / silent / stale vs live), and "silent (n = 24)" is spelled
  out in the legend.
- Panel titles are shortened to fit one line at 8 pt (title 5 wraps to two
  lines; column 2 has spare height). "SQL-only" and the n's are preserved;
  the drift header's "silent subset n = 24" moves to the legend.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- Data (verbatim values from make_figure2_forest_a16.py) -----------------
repeated_orig = [
    ("A1 − A0", -1.8, -5.7, 2.1),
    ("A2 − A0", -4.6, -9.5, 0.0),
    ("A2 − A1", -2.8, -7.7, 1.6),
    ("A3 − A0", 9.8, 4.1, 16.0),
    ("A3 − A1", 11.6, 5.7, 18.0),
]
repeated_corr = [
    ("A1 − A0", -0.5, -5.6, 4.6),
    ("A2 − A0", -4.1, -10.2, 1.5),
    ("A3 − A0", 8.2, -1.0, 18.4),
    ("A3 − A1", 8.7, -1.0, 18.9),
]
drift = [
    ("A1 − A0 (live)", -5.4, -11.3, 0.5),
    ("A4 − A0 (stale)", -2.0, -7.4, 3.4),
    ("A4 − A0 (silent)", 0.0, -6.3, 5.2),
    ("A4 − A1 (stale vs live)", 3.4, -2.0, 9.3),
]
rep_orig = [
    ("A1 − A0", 0.0, -4.6, 4.6),
    ("A3 − A0", 0.8, -6.4, 8.3),
    ("A3 − A1", 0.8, -8.0, 9.5),
]
rep_corr = [
    ("A1 − A0", 3.6, 0.0, 8.7),
    ("A3 − A0", 2.6, -6.1, 11.2),
    ("A3 − A1", -1.0, -11.2, 9.2),
]

# (title lines, rows, column, show x tick labels)
PANELS = [
    (["Repeated-failure split — original labels (n = 97)"], repeated_orig, 0, False),
    (["Repeated-failure split — corrected, SQL-only (n = 49)"], repeated_corr, 0, False),
    (["Drift split — original labels (clean-51, n = 51)"], drift, 0, True),
    (["Replication (Qwen2.5-Coder-32B) — original (n = 97)"], rep_orig, 1, False),
    (["Replication (Qwen2.5-Coder-32B) —", "corrected labels, SQL-only (n = 49)"], rep_corr, 1, True),
]

XLIM = (-20, 25)
FIG_W, FIG_H = 7.0, 3.88
DPI = 300

HDR_FS = 8.0      # panel headers
LAB_FS = 7.5      # row labels
ANN_FS = 7.0      # value annotations
TICK_FS = 7.0     # axis tick labels

MARKER = "#1a5276"
WHISKER = "#5d8aa8"
GO = "#c0392b"

fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI)

# Geometry (inches, origin bottom-left of the figure).
PLOT_TOP = 3.50           # top of the first panel's header area
PLOT_BOT = 0.34           # bottom reserved for tick labels + x label
COL_X = [0.05, 3.53]
SLOT_W = 3.42
HEADER_H = 0.185          # per title line, incl. pad
PANEL_GAP = 0.10
TICK_H = 0.15             # room under a panel that shows tick labels

renderer = fig.canvas.get_renderer()

def text_w_in(s, fontsize, bold=False):
    t = fig.text(0, 0, s, fontsize=fontsize,
                 fontweight="bold" if bold else "normal")
    w = t.get_window_extent(renderer).width / DPI
    t.remove()
    return w

# Row pitch from column 1 (the binding column): 13 rows, 3 one-line headers.
col1_rows = sum(len(r) for _, r, c, _ in PANELS if c == 0)
col1_hdr = sum(len(t) for t, _, c, _ in PANELS if c == 0) * HEADER_H
pitch = (PLOT_TOP - PLOT_BOT - col1_hdr - 2 * PANEL_GAP - TICK_H) / col1_rows

def layout_column(col):
    """Yield (panel_index, axes_rect_inches, title_y_inches) top-down."""
    y = PLOT_TOP
    out = []
    for pi, (title_lines, rows, c, show_ticks) in enumerate(PANELS):
        if c != col:
            continue
        hdr_h = len(title_lines) * HEADER_H
        title_y = y - 0.145  # baseline of the first title line
        axes_top = y - hdr_h
        axes_h = len(rows) * pitch
        axes_bot = axes_top - axes_h
        out.append((pi, axes_bot, axes_h, title_y, len(title_lines)))
        y = axes_bot - (TICK_H if show_ticks else 0.0) - PANEL_GAP
    return out

for col in (0, 1):
    for pi, axes_bot, axes_h, title_y, n_title_lines in layout_column(col):
        title_lines, rows, _, show_ticks = PANELS[pi]
        slot_x = COL_X[col]
        lab_w = max(text_w_in(lab, LAB_FS) for lab, *_ in rows) + 0.05
        ann_w = max(text_w_in(f"{d:+.1f}  [{lo:+.1f}, {hi:+.1f}]", ANN_FS)
                    for _, d, lo, hi in rows) + 0.05
        axes_w = SLOT_W - lab_w - ann_w - 0.06
        axes_x = slot_x + lab_w + 0.03
        ax = fig.add_axes([axes_x / FIG_W, axes_bot / FIG_H,
                           axes_w / FIG_W, axes_h / FIG_H])
        n = len(rows)
        for i, (lab, d, lo, hi) in enumerate(rows):
            ax.errorbar(d, i, xerr=[[d - lo], [hi - d]], fmt="o", ms=4,
                        color=MARKER, ecolor=WHISKER, elinewidth=1.2, capsize=2.5)
            ax.text(1.0 + 0.04 / axes_w, i,
                    f"{d:+.1f}  [{lo:+.1f}, {hi:+.1f}]",
                    transform=ax.get_yaxis_transform(), fontsize=ANN_FS,
                    va="center", ha="left", clip_on=False)
        ax.axvline(0, color="#888", lw=1)
        ax.axvline(12, color=GO, lw=1, ls="--")
        ax.set_xlim(*XLIM)
        ax.set_ylim(n - 0.42, -0.58)
        ax.set_yticks(range(n))
        ax.set_yticklabels([lab for lab, *_ in rows], fontsize=LAB_FS)
        ax.tick_params(axis="y", length=0, pad=2)
        ax.set_xticks([-20, -10, 0, 10, 20])
        if show_ticks:
            ax.tick_params(axis="x", length=3, pad=2, labelsize=TICK_FS)
        else:
            ax.tick_params(axis="x", length=3, labelbottom=False)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        # Panel title, left-aligned to the slot (not the axes).
        for li, line in enumerate(title_lines):
            fig.text(slot_x / FIG_W, (title_y - li * HEADER_H) / FIG_H, line,
                     fontsize=HDR_FS, fontweight="bold", va="baseline")
        # The +12 GO line is labelled in the legend cell (an in-panel label
        # would collide with the first row's value annotation).

# Legend / notes cell (column 2, below the replication panels).
leg_bot = PLOT_BOT
# Top of the cell = bottom of the last column-2 panel, minus its tick room and gap.
col2 = layout_column(1)
last_pi, last_bot, last_h, _, _ = col2[-1]
leg_top = last_bot - TICK_H - PANEL_GAP
lax = fig.add_axes([COL_X[1] / FIG_W, leg_bot / FIG_H,
                    SLOT_W / FIG_W, (leg_top - leg_bot) / FIG_H])
lax.axis("off")
lax.set_xlim(0, SLOT_W)
lax.set_ylim(0, leg_top - leg_bot)
cell_h = leg_top - leg_bot
lx0, lx1, ltx = 0.0, 0.34, 0.44  # sample-line extent and label x (inches, axes coords)
for k, txt in enumerate(["GO margin (+12 points)", "No difference (0)",
                         "Estimate, bootstrap 95% CI"]):
    yy = cell_h - 0.10 - k * 0.21
    if k == 0:
        lax.plot([lx0, lx1], [yy, yy], color=GO, lw=1, ls="--")
    elif k == 1:
        lax.plot([lx0, lx1], [yy, yy], color="#888", lw=1)
    else:
        lax.errorbar((lx0 + lx1) / 2, yy, xerr=[[0.13], [0.13]], fmt="o", ms=4,
                     color=MARKER, ecolor=WHISKER, elinewidth=1.2, capsize=2.5)
    lax.text(ltx, yy, txt, fontsize=7.3, va="center")
lax.text(0, cell_h - 0.10 - 3 * 0.21 - 0.14,
         "A1: failure memory (fingerprinted in the main study);\n"
         "A2: generic episodic memory; A3: generate-and-select;\n"
         "A4: stale memory (frozen pre-drift store). Drift panel:\n"
         "live = acquired after drift; silent = silent-drift (n = 24).",
         fontsize=7.3, va="top")

fig.text(0.5, 0.972, "Paired pass@1 differences by arm contrast and label view",
         ha="center", fontsize=10)
fig.text(0.5, 0.018,
         "Paired difference in pass@1 (percentage points), bootstrap 95% CI",
         ha="center", fontsize=8.5)

out = "/home/hatch/workspace/goals/research-papers-on-agentic-ai-for-data-ai/hidden_files/fig2-forest-wide.png"
fig.savefig(out, dpi=DPI)
print("wrote", out)

# Layout sanity report (title fit within slots; per-panel column widths).
for title_lines, rows, col, _ in PANELS:
    for line in title_lines:
        w = text_w_in(line, HDR_FS, bold=True)
        flag = "  <-- OVERFLOW" if w > SLOT_W else ""
        print(f"title width {w:.2f} in (slot {SLOT_W}) :: {line}{flag}")
    lab_w = max(text_w_in(lab, LAB_FS) for lab, *_ in rows) + 0.05
    ann_w = max(text_w_in(f"{d:+.1f}  [{lo:+.1f}, {hi:+.1f}]", ANN_FS)
                for _, d, lo, hi in rows) + 0.05
    print(f"  panel cols: labels {lab_w:.2f} + axes {SLOT_W - lab_w - ann_w - 0.06:.2f}"
          f" + values {ann_w:.2f} in")
print(f"row pitch: {pitch:.3f} in; panels region {PLOT_TOP - PLOT_BOT:.2f} in")
