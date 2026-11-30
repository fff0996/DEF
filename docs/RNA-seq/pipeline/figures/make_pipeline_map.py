#!/usr/bin/env python3
"""Metro-style schematic of the CLOSHA RNA-seq Analysis Pipeline (SVG).
Redrawn 2026-11-30 from the existing map (RNA-seq_Analysis_Pipeline image) with the same layout, and
the survival module (rna_survival) added: it reads the featureCounts count matrix and the DESeq2
result table, plus a clinical table (sample, time, event)."""
# Run: python3 docs/RNA-seq/pipeline/figures/make_pipeline_map.py, then render the PNG with
# rsvg-convert -w 2120 docs/RNA-seq/pipeline/figures/pipeline.svg -o docs/RNA-seq/pipeline/figures/pipeline.png
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
import metro_map as m  # noqa: E402

PURPLE, BLUE, GREEN, YELLOW, ORANGE = m.PURPLE, m.BLUE, m.GREEN, m.YELLOW, m.ORANGE
RED = "#EF6F6C"
TEAL = "#3BAFB0"
m.NODE_FILL[RED] = "#FEF4F4"
m.NODE_FILL[TEAL] = "#EFF9F9"
STAGES = [(PURPLE, "Preprocessing"), (BLUE, "Read alignment"), (GREEN, "DEG Analysis &amp; Reporting"),
          (TEAL, "Survival Analysis"), (YELLOW, "AS Analysis"), (RED, "AS Visualization")]
W, H = 2120, 1590


def out_right(sx, y, text, lx):
    """Output station at (sx, y) with a dashed line to a label box centred at lx on the same row."""
    rows = text.count("\n") + 1
    h = 22 + 25 * rows
    w = m.label_width(text)
    m.overlay.append(f'<line x1="{sx}" y1="{y}" x2="{lx - w / 2}" y2="{y}" stroke="{ORANGE}" '
                     f'stroke-width="3" stroke-dasharray="7,6"/>')
    m.label_box(lx, y, text, "out")
    m.icon("doc", lx, y - h / 2 - 40)
    m.station(sx, y, ORANGE)


m.reset()
y0 = 350
# ---- preprocessing and alignment
m.route([(135, y0), (785, y0)], PURPLE)
m.route([(648, 213), (648, y0), (785, y0)], PURPLE)
m.route([(785, y0), (950, y0)], BLUE)
m.route([(950, y0), (1383, y0)], GREEN)
# ---- BAM to alternative splicing and to featureCounts
m.route([(950, y0), (950, 432), (65, 432), (65, 940), (343, 940)], YELLOW)
m.route([(343, 940), (708, 940)], RED)
m.route([(950, y0), (950, 484), (110, 484), (110, 705), (1205, 705)], GREEN)
# ---- fgsea plots
m.route([(1205, 705), (1258, 705), (1258, 436), (1777, 436)], GREEN)
m.route([(1205, 705), (1258, 705), (1258, 570), (1735, 570)], GREEN)
m.route([(1205, 705), (1725, 705)], GREEN)
m.route([(1205, 705), (1258, 705), (1258, 835), (1847, 835)], GREEN)
m.route([(1368, 705), (1368, 835), (1430, 835)], GREEN)
# ---- DESeq2 table to reporting modules and survival
m.route([(803, 705), (803, 990), (1303, 990)], GREEN)
m.route([(803, 990), (803, 1133), (1243, 1133)], GREEN)
m.route([(803, 1133), (803, 1272), (1258, 1272)], GREEN)
m.route([(803, 1272), (803, 1500), (1400, 1500)], TEAL)

# ---- nodes
m.node(305, y0, "fastp", w=180, color=PURPLE)
m.node(648, 213, "STAR2_index", w=278, color=PURPLE)
m.node(785, y0, "STAR2", w=202, color=PURPLE)
m.node(1165, y0, "TPMCalculator", w=308, color=GREEN)
m.node(280, 705, "featurecounts", w=290, color=GREEN)
m.node(650, 705, "DESeq2", w=216, color=GREEN)
m.node(1000, 705, "fgsea_analysis", w=296, color=GREEN)
m.node(1516, 436, "Fgsea_plot_enrichment", w=402, color=GREEN)
m.node(1496, 570, "Fgsea_plot_network", w=360, color=GREEN)
m.node(1490, 705, "Fgsea_plot_barplot", w=350, color=GREEN)
m.node(1600, 835, "Fgsea_plot_heatmap", w=368, color=GREEN)
m.node(180, 940, "rMATS", w=200, color=YELLOW)
m.node(527, 940, "ggsashimi", w=242, color=RED)
m.node(1068, 990, "RNA_ExpressionViz", w=354, color=GREEN)
m.node(1038, 1133, "Gene_network", w=294, color=GREEN)
m.node(1046, 1272, "Cluster_profiler", w=310, color=GREEN)
m.node(1150, 1500, "survival_analysis", w=310, color=TEAL)

# ---- inputs
m.tag(135, y0, "FASTQ.GZ", "in", gap=50, icon="fastq")
m.tag(440, y0, "FASTQ.GZ", "in", gap=50, icon="fastq")
m.refs(648, 213, [("REF.FASTA", "fasta")])
m.tag(950, y0, "BAM", "in", gap=50, icon="bam")
m.tag(483, 705, "count matrix (CSV)", "in", gap=50)
m.tag(803, 705, "table (CSV)", "in", gap=50)
m.tag(343, 940, "AS results (TXT)", "in", gap=50)
m.refs(1150, 1500, [("clinical data (CSV, TSV)", "doc")])   # the only input added by the survival module

# ---- outputs
m.tag(1383, y0, "TPM matrix (CSV)", "out", gap=50)
# fgsea_results: label left of its station, as in the original map
m.overlay.append('<line x1="1205" y1="705" x2="1205" y2="648" stroke="%s" stroke-width="3" stroke-dasharray="7,6"/>' % ORANGE)
m.label_box(1145, 612, "fgsea_results\n(CSV, RDS)", "out")
m.icon("doc", 1145, 537)
m.station(1205, 705, ORANGE)
m.tag(708, 940, "Sashimi plots\n(PNG, SVG, PDF)", "out", gap=50)
out_right(1777, 436, "enrichment barplot\n(PNG, SVG)", 1955)
out_right(1735, 570, "network results (CSV)\nplot (PNG, SVG)", 1925)
out_right(1725, 705, "barplot\n(PNG, SVG)", 1855)
out_right(1847, 835, "Heatmap\n(PNG, SVG)", 1975)
out_right(1303, 990, "Correlation map, Heatmap,\nMA plot, Volcano plot (PNG, SVG)", 1560)
out_right(1243, 1133, "Limma network\n(HTML)", 1405)
out_right(1258, 1272, "Table (CSV)\nPlot (PNG, SVG)", 1418)
out_right(1400, 1500, "KM plots, Cox forest (PNG, SVG)\nCox &amp; KM tables (TSV)", 1680)

m.save(HERE / "pipeline.svg", W, H, "RNA-seq Analysis Pipeline", STAGES, 1090)
# move the Input/Output format legend 70 px left so it clears the DESeq2 trunk at x = 803
p = HERE / "pipeline.svg"
t = p.read_text()
for a, b in [('cx="560"', 'cx="490"'), ('x1="574"', 'x1="504"'), ('x2="620"', 'x2="550"'), ('x="635"', 'x="565"')]:
    t = t.replace(a, b)
p.write_text(t)
