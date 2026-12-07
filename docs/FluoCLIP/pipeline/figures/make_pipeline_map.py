#!/usr/bin/env python3
"""Metro-style schematic of the CLOSHA FluoCLIP_Focus_QC pipeline (SVG):
fluoclip_prepare -> fluoclip_inference (GPU) -> fluoclip_report."""
# Run: python3 docs/FluoCLIP/pipeline/figures/make_pipeline_map.py, then
# rsvg-convert -w 2120 docs/FluoCLIP/pipeline/figures/pipeline.svg -o docs/FluoCLIP/pipeline/figures/pipeline.png
# The canvas is narrow (three rows) so that the labels stay readable at 800 px (Figure Guide 3.2.1).
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
import metro_map as m  # noqa: E402

PURPLE, BLUE, GREEN = m.PURPLE, m.BLUE, m.GREEN
W, H = 1060, 1270
y1, y2, y3 = 350, 670, 960
xL, xR = 80, 980

m.reset()
m.route([(130, y1), (790, y1)], PURPLE)
m.route([(790, y1), (xR, y1), (xR, y2), (290, y2)], BLUE)
m.route([(290, y2), (xL, y2), (xL, y3), (820, y3)], GREEN)

m.node(470, y1, "fluoclip_prepare", w=390, color=PURPLE)
m.node(630, y2, "fluoclip_inference", w=410, color=BLUE)
m.node(400, y3, "fluoclip_report", w=370, color=GREEN)
m.refs(470, y1, [("Sample sheet (CSV)", "doc")])
m.refs(630, y2, [("Trained model (CKPT)", "doc")])

m.tag(130, y1, "TIF, PNG, JPG", "in", gap=50, icon="folder")
m.tag(790, y1, "PNG, CSV", "in", gap=50)
m.tag(290, y2, "JSON, CSV", "in", gap=50)
m.tag(820, y3, "Focus quality table\n(CSV)", "out", gap=50)

m.save(HERE / "pipeline.svg", W, H, "FluoCLIP_Focus_QC",
       [(PURPLE, "Image preparation"), (BLUE, "Focus rank prediction (GPU)"), (GREEN, "Good / Moderate / Bad report")], 1110)
