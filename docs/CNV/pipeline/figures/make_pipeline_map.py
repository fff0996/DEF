#!/usr/bin/env python3
"""Metro-style schematic of the CLOSHA Somatic_Copy_Number_Variation_Pipeline (SVG). One pipeline serves tumor-normal
and tumor-only runs: with no NormalID in sample_data, cnv_facets writes a header-only summary and
cnvkit_call / cnv_summary run without purity correction (2026-11-17).
2026-11-23: preprocessing row (fastp -> bwa_mem -> samtools_sort -> GATK_MarkDuplicates) added, wired as in the
pipeline registered on CLOSHA (user's workflow screenshot): the MarkDuplicates BAM folder feeds cnv_facets,
cnvkit_reference and cnvkit_call."""
# Run: python3 docs/CNV/pipeline/figures/make_pipeline_map.py, then render the PNGs with
# rsvg-convert -w 2500 docs/CNV/pipeline/figures/pipeline.svg -o docs/CNV/pipeline/figures/pipeline.png
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
import metro_map as m  # noqa: E402

PURPLE, BLUE, GREEN, YELLOW = m.PURPLE, m.BLUE, m.GREEN, m.YELLOW
TEAL = "#3BAFB0"                       # preprocessing line (not used by the other stages)
m.NODE_FILL[TEAL] = "#EFF9F9"
STAGES = [(TEAL, "Preprocessing (FASTQ to BAM)"), (PURPLE, "Normal reference"), (BLUE, "Purity &amp; ploidy (FACETS)"),
          (GREEN, "Copy-number calling"), (YELLOW, "Results &amp; report")]
W = 2500

# ---------------------------------------------------------------- pipeline
m.reset()
yA, yR = 380, 620                      # preprocessing row and its return line
yT, yM, yL = 900, 1470, 1810
# Preprocessing row, returning to the left edge and down to the BAM junction
m.route([(175, yA), (1940, yA), (1940, yR), (90, yR), (90, yM), (300, yM)], TEAL)
for x, t in [(400, "fastp"), (800, "bwa_mem"), (1250, "samtools_sort"), (1720, "GATK_\nMarkDuplicates")]:
    m.node(x, yA, t, color=TEAL)
m.tag(175, yA, "FASTQ.GZ", "in", gap=50, icon="fastq")
m.tag(593, yA, "FASTQ.GZ", "in", gap=50, icon="fastq")
m.tag(1036, yA, "BAM", "in", gap=50, icon="bam")
m.tag(1477, yA, "BAM", "in", gap=50, icon="bam")
m.refs(800, yA, [("REF.FASTA", "fasta")])
# BAM folder feeds FACETS (top), the normal reference (middle) and cnvkit_call (bottom)
m.route([(300, yM), (300, yT), (1560, yT), (1560, yM)], BLUE)
m.route([(1560, yT), (2150, yT), (2150, yM)], BLUE)
m.route([(300, yM), (1450, yM)], PURPLE)
m.route([(300, yM), (300, yL), (1390, yL), (1390, yM)], GREEN)
m.route([(1450, yM), (2150, yM)], GREEN)
m.route([(2150, yM), (2150, yM + 170)], YELLOW)
# per-module output stubs
m.route([(700, yT), (700, yT + 150)], YELLOW)
m.route([(700, yM), (700, yM + 150)], YELLOW)
m.route([(1520, yM), (1520, yM + 170)], YELLOW)

m.node(700, yT, "cnv_facets", color=BLUE)
m.node(700, yM, "cnvkit_\nreference", color=PURPLE)
m.node(1450, yM, "cnvkit_call", color=GREEN)
m.node(2150, yM, "cnv_summary", color=GREEN)

m.refs(700, yT, [("SNP sites (.vcf.gz)", "vcf")])
m.refs(700, yM, [("REF.FASTA", "fasta"), ("Targets (.bed)", "doc"), ("refFlat (.txt)", "fasta")])
m.refs(1400, yM, [("Genes (.txt)", "doc")])

m.tag(1250, yR, "BAM", "in", gap=40, icon="bam")
m.tag(1150, yT, "TSV", "in", gap=50, icon="doc")
m.tag(1100, yM, "CNN", "in", gap=50, icon="doc")
m.tag(1800, yM, "TSV", "in", gap=50, icon="doc")
m.tag(850, yL, "BAM", "in", above=False, gap=50, icon="bam")

m.outputs(700, yT + 150, ["TSV", "PDF", "PNG"], above=False, gap=30)
m.outputs(700, yM + 150, ["CNN", "BED", "TSV"], above=False, gap=30)
m.outputs(1520, yM + 170, ["TSV", "SEG", "PDF", "PNG"], above=False, gap=46, dx=170)
m.outputs(2150, yM + 170, ["TSV", "SEG", "PDF", "PNG", "HTML"], above=False, gap=46)
m.save(HERE / "pipeline.svg", W, 2420, "Somatic_Copy_Number_Variation_Pipeline", STAGES, 2140)
