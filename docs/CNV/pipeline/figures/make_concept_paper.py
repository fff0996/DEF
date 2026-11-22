#!/usr/bin/env python3
"""Pipeline concept figure of Somatic_Copy_Number_Variation_Pipeline, retouched from a CC BY paper.

Adapted from Ha G, Roth A, Khattra J, et al. TITAN: inference of copy number architectures
in clonal cell populations from tumor whole-genome sequence data. Genome Res 24, 1881-1893
(2014). https://doi.org/10.1101/gr.180281.114  Fig. 2A and 2B. CC BY 4.0.
Changes: portal style and large type; (A) one tumor clone instead of several (the pipeline
estimates one purity), the observed signal written with purity p instead of the normal
proportion n; (B) the TITAN workflow mapped onto this pipeline's modules (cnvkit_reference
and cnvkit_call for the depth ratio, cnv_facets for the allele counts and the purity/ploidy
fit, cnv_summary for the cohort), the probabilistic model (Fig. 2C, 2D) left out.
Papers checked first: the SEQC2 CNV benchmark (Genome Biol 2024, CC BY) has result figures
only; ASCAT (PNAS 2010) has no licence in Europe PMC; FACETS (NAR 2016) is CC BY-NC.
Replaces the self-drawn make_concept.py figure.

Run: python3 docs/CNV/pipeline/figures/make_concept_paper.py   (writes concept.svg; PNG is
rendered with cairosvg and the Pretendard font, 1500 px design width x2).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent / "concept.svg"
FONT = "Pretendard, 'Noto Sans KR', sans-serif"
TXT, SUB, POINT, ARROW = "#222222", "#3A3A3A", "#32549C", "#3A3A3A"
NORMAL, TUMOR, CHROM, LOSS = "#FFFFFF", "#DCE9F7", "#4A4F5A", "#E58A3B"
ROLE = {"in": ("#E6ECF7", "#32549C"), "mid": ("#FFF3D1", "#D99A16"), "out": ("#DDF1E4", "#2E8B57")}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=30, weight=500, anchor="middle", color=TXT, italic=False):
    lines = s.split("\n")
    lh = size * 1.22
    y0 = y - (len(lines) - 1) * lh / 2
    st = ' font-style="italic"' if italic else ""
    return "\n".join(f'<text x="{x:.1f}" y="{y0 + i * lh:.1f}" font-family="{FONT}" font-size="{size}" '
                     f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" '
                     f'dominant-baseline="central"{st}>{esc(ln)}</text>' for i, ln in enumerate(lines))


def node(cx, cy, w, h, label, role, size=28, weight=600):
    fill, stroke = ROLE[role]
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="22" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="3.5"/>\n' + text(cx, cy, label, size, weight))


def arrow(pts, color=ARROW, width=4, dashed=False):
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="10 8"' if dashed else ""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash} '
            f'stroke-linejoin="round" marker-end="url(#ah)"/>')


def cell(cx, cy, r, fill, n_full, n_short=0):
    """A cell with its copies of one chromosome region (full bars) and lost copies (short bars)."""
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#7A8494" stroke-width="3"/>']
    bars = [("full", i) for i in range(n_full)] + [("lost", i) for i in range(n_short)]
    total = len(bars)
    for k, (kind, _) in enumerate(bars):
        y = cy + (k - (total - 1) / 2) * 16
        if kind == "full":
            out.append(f'<rect x="{cx - 26}" y="{y - 5}" width="52" height="10" rx="5" fill="{CHROM}"/>')
        else:
            out.append(f'<rect x="{cx - 26}" y="{y - 5}" width="22" height="10" rx="5" fill="{CHROM}"/>')
            out.append(f'<rect x="{cx - 2}" y="{y - 5}" width="28" height="10" rx="5" fill="none" '
                       f'stroke="{LOSS}" stroke-width="2.5" stroke-dasharray="5 4"/>')
    return "\n".join(out)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" '
            f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{ARROW}"/></marker></defs>\n'
            f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>\n{body}\n</svg>\n')


def concept():
    W, H = 1500, 1180
    b = []
    # A: a tumor sample is a mixture
    b.append(text(40, 46, "A", 38, 800, "start", POINT))
    b.append(text(84, 46, "A tumor sample mixes normal and tumor cells", 32, 700, "start"))
    # group of cells (normal: 2 copies, tumor: 1 copy, region with a deletion)
    pos = [(150, 190, "n"), (255, 150, "t"), (255, 255, "t"), (360, 195, "n"), (465, 150, "t"),
           (465, 255, "t"), (570, 200, "t"), (150, 300, "n")]
    for x, y, k in pos:
        b.append(cell(x, y, 48, NORMAL if k == "n" else TUMOR, 2 if k == "n" else 1, 0 if k == "n" else 1))
    b.append(f'<circle cx="80" cy="390" r="16" fill="{NORMAL}" stroke="#7A8494" stroke-width="3"/>')
    b.append(text(108, 390, "normal cell: 2 copies", 26, 500, "start", SUB))
    b.append(f'<circle cx="400" cy="390" r="16" fill="{TUMOR}" stroke="#7A8494" stroke-width="3"/>')
    b.append(text(428, 390, "tumor cell: 1 copy (deletion)", 26, 500, "start", SUB))
    b.append(arrow([(660, 220), (760, 220)]))
    b.append(text(1110, 150, "measured copy number", 30, 700))
    b.append(text(1110, 215, "= (1 − p) × 2  +  p × 1", 34, 700, color=POINT))
    b.append(text(1110, 270, "p = tumor purity (fraction of tumor cells)", 26, 500, color=SUB))
    b.append(text(1110, 330, "at p = 0.3 a one-copy loss looks like 1.7 copies:\n"
                             "purity is needed to call it a loss of one copy", 26, 500, color=SUB))

    # B: workflow
    y0 = 470
    b.append(text(40, y0, "B", 38, 800, "start", POINT))
    b.append(text(84, y0, "Two signals, one fit", 32, 700, "start"))
    nb, tb = (230, 590), (230, 790)
    b.append(node(*nb, 300, 96, "Normal BAM", "in", 30))
    b.append(node(*tb, 300, 96, "Tumor BAM", "in", 30))
    snp, depth = (720, 590), (720, 790)
    b.append(node(*snp, 470, 110, "SNPs heterozygous in the normal:\nallele counts in the tumor", "mid", 26))
    b.append(node(*depth, 470, 110, "Read depth per bin:\ntumor / normal reference (log ratio)", "mid", 26))
    b.append(arrow([(nb[0] + 152, nb[1]), (snp[0] - 237, snp[1])]))
    b.append(arrow([(tb[0] + 152, tb[1] - 30), (snp[0] - 237, snp[1] + 30)]))
    b.append(arrow([(tb[0] + 152, tb[1]), (depth[0] - 237, depth[1])]))
    b.append(text(snp[0], snp[1] - 80, "cnv_facets", 26, 700, color=POINT))
    b.append(text(depth[0], depth[1] + 80, "cnvkit_reference + cnvkit_call", 26, 700, color=POINT))
    b.append(text(depth[0], depth[1] + 118, "(the normal reference is built from the normal BAMs)", 24, 500, color=SUB))
    fit = (1220, 690)
    b.append(node(*fit, 420, 230, "Joint fit\npurity · ploidy\ncopy number of each allele\nLOH", "out", 30, 700))
    b.append(arrow([(snp[0] + 237, snp[1]), (fit[0] - 212, fit[1] - 50)]))
    b.append(arrow([(depth[0] + 237, depth[1]), (fit[0] - 212, fit[1] + 50)]))
    b.append(arrow([(fit[0], fit[1] + 117), (fit[0], 950)]))
    b.append(node(fit[0], 1010, 420, 110, "Calls per gene and segment", "out", 28))
    b.append(text(fit[0], 1095, "cohort summary: cnv_summary", 26, 700, color=POINT))
    # legend of roles
    x = 80
    for role, lab in [("in", "Input"), ("mid", "Signal"), ("out", "Result")]:
        fill, stroke = ROLE[role]
        b.append(f'<rect x="{x}" y="{1110 - 16}" width="44" height="32" rx="10" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="3"/>')
        b.append(text(x + 58, 1110, lab, 26, 500, "start", SUB))
        x += 210
    return svg(W, H, "\n".join(b))


if __name__ == "__main__":
    OUT.write_text(concept(), encoding="utf-8")
    print(OUT)
