#!/usr/bin/env python3
"""Concept figures of the CNV modules retouched from CC BY paper figures.

cnvkit_reference_concept.svg
    Adapted from Talevich E, Shain AH, Botton T, Bastian BC. CNVkit: Genome-Wide
    Copy Number Detection and Visualization from Targeted DNA Sequencing.
    PLoS Comput Biol 12, e1004873 (2016). https://doi.org/10.1371/journal.pcbi.1004873
    Fig. 1, right half ("Initial configuration"). CC BY 4.0.
    Changes: redrawn in the portal style (fonts, colours), large type for the
    portal page, steps numbered, normal samples drawn as several BAMs, the
    per-normal noise check of this module (normal_qc.tsv) added, the hand-off
    to cnvkit_call added.

cnvkit_call_concept.svg
    Adapted from the same CNVkit paper, Fig. 1, left half ("Typical workflow").
    CC BY 4.0. Changes: portal style and large type, steps numbered, the
    optional FACETS recentring and integer copy-number call of this module
    added, call categories and their plot colours added.

cnv_facets_concept.svg
    Adapted from Zaccaria S, Raphael BJ. Accurate quantification of
    copy-number aberrations and whole-genome duplications in multi-sample
    tumor sequencing data. Nat Commun 11, 4301 (2020).
    https://doi.org/10.1038/s41467-020-17967-y  Fig. 1b and 1d. CC BY 4.0.
    Changes: one tumor-normal pair instead of several samples; the two
    signals drawn as FACETS shows them (log-ratio and log-odds-ratio) instead
    of RDR and BAF; segments grouped by copy-number state written as
    total/minor (FACETS tcn/lcn) with the 2/1 level (dipLogR); clone
    proportions and WGD selection left out; snp-pileup input and the
    purity/ploidy output added. Values are schematic (purity 0.8, ploidy 2).
    The FACETS paper itself (Shen & Seshan, NAR 2016) is CC BY-NC and is not used.

cnv_summary_concept.svg
    Adapted from Franch-Exposito S. et al. CNApp, a tool for the
    quantification of copy number alterations and integrative analysis
    revealing clinical implications. eLife 9, e50267 (2020).
    https://doi.org/10.7554/eLife.50267  Fig. 1. CC BY 4.0.
    Changes: portal style and large type; the input box lists this module's
    inputs; section 1 holds the per-sample scores it computes, section 2 the
    cohort region profiles it draws, and CNApp's survival, statistical tests
    and classifier sections are replaced by the report and SEG export.
    maftools (Genome Res 2018) is CC BY-NC and is not used.

Run: python3 make_paper_concepts.py [out_dir]   (writes SVG next to this script by default;
PNG is rendered separately with cairosvg and the Pretendard font).
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent
FONT = "Pretendard, 'Noto Sans KR', sans-serif"
TXT, SUB, POINT = "#222222", "#3A3A3A", "#32549C"
ARROW = "#3A3A3A"
# file roles as in the source figure: input, intermediate, output
ROLE = {
    "in":  ("#E6ECF7", "#32549C"),
    "mid": ("#FFF3D1", "#D99A16"),
    "out": ("#DDF1E4", "#2E8B57"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=30, weight=500, anchor="middle", color=TXT, italic=False):
    lines = s.split("\n")
    lh = size * 1.22
    y0 = y - (len(lines) - 1) * lh / 2
    st = ' font-style="italic"' if italic else ""
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x:.1f}" y="{y0 + i * lh:.1f}" font-family="{FONT}" '
                   f'font-size="{size}" font-weight="{weight}" fill="{color}" '
                   f'text-anchor="{anchor}" dominant-baseline="central"{st}>{esc(ln)}</text>')
    return "\n".join(out)


def node(cx, cy, w, h, label, role, size=30, weight=600):
    fill, stroke = ROLE[role]
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" '
            f'rx="{h / 2:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="3.5"/>\n'
            + text(cx, cy, label, size, weight))


def stack(cx, cy, w, h, label, role, n=3, size=30):
    """Several files of the same kind (one per normal sample)."""
    parts = []
    for i in range(n - 1, 0, -1):
        fill, stroke = ROLE[role]
        parts.append(f'<rect x="{cx - w / 2 + 12 * i:.1f}" y="{cy - h / 2 - 12 * i:.1f}" '
                     f'width="{w}" height="{h}" rx="{h / 2:.1f}" fill="{fill}" '
                     f'stroke="{stroke}" stroke-width="3" opacity="0.85"/>')
    parts.append(node(cx, cy, w, h, label, role, size))
    return "\n".join(parts)


def arrow(pts, dashed=False, color=ARROW, width=4):
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="10 9"' if dashed else ""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash} '
            f'stroke-linejoin="round" marker-end="url(#ah)"/>')


def step(x, y, n, label, anchor="start", size=28):
    badge = (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="{POINT}"/>'
             + text(x, y + 1, str(n), 26, 700, color="#FFFFFF"))
    tx = x + 34 if anchor == "start" else x - 34
    return badge + "\n" + text(tx, y, label, size, 600, anchor, POINT)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">\n<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" '
            f'refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{ARROW}"/></marker></defs>\n'
            f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>\n{body}\n</svg>\n')


def legend(x, y):
    out = []
    for i, (role, lab) in enumerate([("in", "Input"), ("mid", "Intermediate"), ("out", "Output")]):
        fill, stroke = ROLE[role]
        xx = x + i * 270
        out.append(f'<rect x="{xx}" y="{y - 16}" width="44" height="32" rx="16" fill="{fill}" '
                   f'stroke="{stroke}" stroke-width="3"/>')
        out.append(text(xx + 58, y, lab, 28, 500, "start", SUB))
    return "\n".join(out)


def cnvkit_reference():
    W, H = 1500, 1170
    b = []
    # Row 1: bins from the genome and the capture targets
    b.append(step(70, 70, 1, "Make bins (once per capture kit)"))
    b.append(node(230, 210, 330, 110, "Genome\n(FASTA)", "in"))
    b.append(node(720, 210, 330, 110, "Accessible\nregions (BED)", "mid"))
    b.append(arrow([(395, 210), (548, 210)]))
    b.append(text(472, 150, "skip N runs", 26, 500, color=SUB))
    b.append(node(1230, 210, 330, 110, "Target bins\n(BED)", "in"))
    b.append(node(975, 400, 360, 110, "Off-target bins\n(BED)", "mid"))
    b.append(arrow([(720, 265), (720, 400), (788, 400)]))
    b.append(arrow([(1230, 265), (1230, 400), (1162, 400)]))
    b.append(text(975, 300, "divide the space\nbetween targets", 26, 500, color=SUB))

    # Row 2: coverage of every normal sample
    b.append(step(70, 545, 2, "Count reads in every bin of each normal"))
    b.append(stack(240, 700, 330, 110, "Normal BAMs", "in"))
    b.append(stack(780, 700, 330, 110, "Bin coverages", "mid"))
    b.append(arrow([(410, 700), (606, 700)]))
    b.append(arrow([(975, 455), (975, 560), (830, 560), (830, 634)]))
    b.append(text(995, 510, "target + off-target bins", 26, 500, "start", SUB))

    # Row 3: combine into the reference; noise of each normal
    b.append(step(70, 860, 3, "Combine normals"))
    b.append(node(1230, 700, 330, 110, "Genome\n(GC, repeats)", "in"))
    b.append(node(780, 960, 380, 110, "Reference\n(reference.cnn)", "out", weight=700))
    b.append(arrow([(780, 768), (780, 896)]))
    b.append(arrow([(1230, 755), (1230, 960), (980, 960)]))
    b.append(text(800, 832, "expected depth\nand spread per bin", 26, 500, "start", SUB))
    b.append(text(780, 1046, "+ noise of each normal vs. the reference (normal_qc.tsv)", 26, 600, "middle", POINT))
    b.append(arrow([(570, 960), (420, 960)], dashed=True, color=POINT))
    b.append(text(300, 960, "cnvkit_call", 30, 700, color=POINT))
    b.append(legend(80, 1125))
    return svg(W, H, "\n".join(b))


CALL = {"DEEPDEL": "#2166AC", "LOSS": "#67A9CF", "NEUTRAL": "#7F7F7F",
        "GAIN": "#EF8A62", "AMP": "#B2182B"}


def cnvkit_call():
    W, H = 1500, 1260
    b = []
    cx, sx = 720, 1230          # main column, side inputs
    rows = [190, 420, 650, 880, 1090]
    b.append(node(cx, rows[0], 360, 110, "Tumor BAM", "in"))
    b.append(node(cx, rows[1], 360, 110, "Bin coverages", "mid"))
    b.append(node(cx, rows[2], 360, 110, "Copy ratio\n(.cnr)", "out"))
    b.append(node(cx, rows[3], 360, 110, "Copy segments\n(.cns)", "out"))
    b.append(node(cx, rows[4], 420, 110, "Calls per segment\nand gene", "out", weight=700))
    for y0, y1 in zip(rows, rows[1:]):
        b.append(arrow([(cx, y0 + 57), (cx, y1 - 61)]))
    b.append(step(60, 305, 1, "Count reads\nin every bin"))
    b.append(step(60, 535, 2, "Normalize to\nthe reference,\ncorrect biases"))
    b.append(step(60, 765, 3, "Segment\n(CBS)"))
    b.append(step(60, 985, 4, "Call copy\nnumber"))
    b.append(node(sx, rows[1], 340, 110, "Target + off-target\nbins", "in", size=28))
    b.append(node(sx, rows[2], 340, 110, "Reference\n(reference.cnn)", "in", size=28))
    b.append(arrow([(sx - 172, rows[1]), (cx + 186, rows[1])]))
    b.append(arrow([(sx - 172, rows[2]), (cx + 186, rows[2])]))
    b.append(text(sx, rows[1] + 82, "from cnvkit_reference", 26, 500, color=SUB))
    b.append(text(sx, rows[2] + 82, "GC, size, repeats", 26, 500, color=SUB))
    # optional FACETS correction
    fill, stroke = ROLE["in"]
    b.append(f'<rect x="{sx - 170}" y="{rows[4] - 125}" width="340" height="140" rx="40" '
             f'fill="{fill}" stroke="{stroke}" stroke-width="3.5" stroke-dasharray="12 8"/>')
    b.append(text(sx, rows[4] - 55, "FACETS (optional)\npurity, 2/1 regions", 28, 600))
    b.append(arrow([(sx - 172, rows[4] - 55), (sx - 260, rows[4] - 55), (sx - 260, rows[4]),
                    (cx + 216, rows[4])], dashed=True, color=POINT))
    b.append(text(sx, rows[4] + 48, "recentre on 2/1,\ninteger copy number", 26, 600, color=POINT))
    # call categories with plot colours
    names = ["DEEPDEL", "LOSS", "NEUTRAL", "GAIN", "AMP"]
    x = 270
    for n in names:
        b.append(f'<rect x="{x}" y="{H - 62}" width="34" height="34" rx="6" fill="{CALL[n]}"/>')
        b.append(text(x + 46, H - 45, n, 27, 600, "start", SUB))
        x += 46 + len(n) * 19 + 50
    b.append(legend(560, 70))
    return svg(W, H, "\n".join(b))


def _facets_values(purity=0.8):
    """Schematic log-ratio and |log-odds-ratio| of a tumor with ploidy 2."""
    out = {}
    for st in ["2/1", "3/1", "2/0", "1/0", "4/2"]:
        t, m = map(int, st.split("/"))
        depth = purity * t + 2 * (1 - purity)
        lr = math.log2(depth / 2)
        baf = (purity * m + (1 - purity)) / depth
        lor = abs(math.log(baf / (1 - baf)))
        out[st] = (lr, lor)
    return out


STATE = {"2/1": "#7F7F7F", "3/1": "#EF8A62", "2/0": "#C2559B", "1/0": "#67A9CF", "4/2": "#B2182B"}


def cnv_facets():
    W, H = 1500, 1180
    rnd = random.Random(7)
    val = _facets_values()
    b = []
    # inputs
    for x, lab in [(260, "Tumor BAM"), (750, "Normal BAM"), (1240, "Common SNPs\n(VCF)")]:
        b.append(node(x, 95, 330, 104, lab, "in", size=29))
    for x in (260, 750, 1240):
        b.append(arrow([(x, 150), (x, 218)]))
    b.append(text(750, 248, "snp-pileup: reads of each allele at every SNP", 28, 600, color=POINT))

    # A: two signals along the genome
    b.append(text(60, 320, "A", 36, 800, "start", POINT))
    b.append(text(102, 320, "Two signals per SNP", 30, 700, "start"))
    x0, x1 = 150, 760
    tracks = [("log-ratio", 360, 600, -1.3, 1.3, 0), ("log-odds-ratio", 640, 900, -3.0, 3.0, 1)]
    segs = [(0.0, 0.24, "2/1"), (0.24, 0.42, "3/1"), (0.42, 0.55, "2/1"),
            (0.55, 0.72, "2/0"), (0.72, 0.86, "1/0"), (0.86, 1.0, "4/2")]
    for name, ya, yb, lo, hi, kind in tracks:
        def Y(v, ya=ya, yb=yb, lo=lo, hi=hi):
            return yb - (v - lo) / (hi - lo) * (yb - ya)
        b.append(f'<rect x="{x0}" y="{ya}" width="{x1 - x0}" height="{yb - ya}" fill="#FFFFFF" '
                 f'stroke="#9AA3B2" stroke-width="2"/>')
        b.append(f'<line x1="{x0}" y1="{Y(0):.1f}" x2="{x1}" y2="{Y(0):.1f}" stroke="#9AA3B2" '
                 f'stroke-width="2" stroke-dasharray="6 6"/>')
        b.append(f'<text x="{x0 - 22}" y="{(ya + yb) / 2:.1f}" font-family="{FONT}" font-size="27" '
                 f'font-weight="600" fill="{TXT}" text-anchor="middle" '
                 f'transform="rotate(-90 {x0 - 22} {(ya + yb) / 2:.1f})">{name}</text>')
        for s0, s1, st in segs:
            lr, lor = val[st]
            n = int((s1 - s0) * 90)
            for _ in range(n):
                gx = x0 + (s0 + rnd.random() * (s1 - s0)) * (x1 - x0)
                if kind == 0:
                    v = lr + rnd.gauss(0, 0.16)
                else:
                    v = rnd.choice([-1, 1]) * lor + rnd.gauss(0, 0.32)
                v = max(lo + 0.05, min(hi - 0.05, v))
                b.append(f'<circle cx="{gx:.1f}" cy="{Y(v):.1f}" r="3.6" fill="#B8BEC8"/>')
            xs0, xs1 = x0 + s0 * (x1 - x0), x0 + s1 * (x1 - x0)
            levels = [lr] if kind == 0 else ([lor, -lor] if lor > 0.01 else [0])
            for lv in levels:
                b.append(f'<line x1="{xs0:.1f}" y1="{Y(lv):.1f}" x2="{xs1:.1f}" y2="{Y(lv):.1f}" '
                         f'stroke="{STATE[st]}" stroke-width="7" stroke-linecap="round"/>')
    for s0, s1, st in segs:
        xm = x0 + (s0 + s1) / 2 * (x1 - x0)
        b.append(text(xm, 935, st, 27, 700, color=STATE[st]))
    b.append(text((x0 + x1) / 2, 980, "genome position", 27, 500, color=SUB))

    # B: segments grouped into copy-number states
    b.append(text(830, 320, "B", 36, 800, "start", POINT))
    b.append(text(872, 320, "Fit copy-number states", 30, 700, "start"))
    bx0, bx1, by0, by1 = 930, 1430, 360, 900
    def BX(v):
        return bx0 + 50 + v / 2.5 * (bx1 - bx0 - 110)
    def BY(v):
        return by1 - (v + 1.1) / 2.2 * (by1 - by0)
    b.append(f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" fill="#FFFFFF" '
             f'stroke="#9AA3B2" stroke-width="2"/>')
    b.append(f'<line x1="{bx0}" y1="{BY(0):.1f}" x2="{bx1}" y2="{BY(0):.1f}" stroke="#7B5BA6" '
             f'stroke-width="3" stroke-dasharray="10 7"/>')
    b.append(text((bx0 + bx1) / 2, BY(0) + 30, "dipLogR (2/1 level)", 26, 600, "middle", "#7B5BA6"))
    for st, (lr, lor) in val.items():
        for _ in range(9):
            px, py = BX(lor + rnd.gauss(0, 0.07)), BY(lr + rnd.gauss(0, 0.05))
            b.append(f'<rect x="{px - 8:.1f}" y="{py - 8:.1f}" width="16" height="16" rx="3" '
                     f'fill="{STATE[st]}" opacity="0.9"/>')
        lx = BX(lor) + (44 if lor < 2 else -44)
        b.append(text(lx, BY(lr) - 34, st, 30, 800, "start" if lor < 2 else "end", STATE[st]))
    b.append(f'<text x="{bx0 - 22}" y="{(by0 + by1) / 2:.1f}" font-family="{FONT}" font-size="27" '
             f'font-weight="600" fill="{TXT}" text-anchor="middle" '
             f'transform="rotate(-90 {bx0 - 22} {(by0 + by1) / 2:.1f})">segment log-ratio</text>')
    b.append(text((bx0 + bx1) / 2, 935, "allelic imbalance (|log-odds-ratio|)", 27, 600))
    b.append(text((bx0 + bx1) / 2, 980, "labels: total / minor copy number", 26, 500, color=SUB))

    # output
    b.append(arrow([(750, 1010), (750, 1050)]))
    b.append(node(750, 1110, 980, 100, "Purity · ploidy · total/minor copy number per segment",
                  "out", size=30, weight=700))
    return svg(W, H, "\n".join(b))


def band(y, h, color, title, items, cols=2):
    out = [f'<rect x="60" y="{y}" width="1380" height="{h}" rx="18" fill="{color}"/>',
           text(750, y + 46, title, 32, 700)]
    cw = 1380 / cols
    rows = max(1, math.ceil(len(items) / cols))
    rh = (h - 96) / rows
    for i, it in enumerate(items):
        r, c = divmod(i, cols)
        cx = 60 + cw * c + cw / 2
        cy = y + 96 + rh * r + rh / 2
        out.append(text(cx, cy, it, 28, 500))
    return "\n".join(out)


def cnv_summary():
    W, H = 1500, 1330
    b = []
    b.append(f'<rect x="300" y="40" width="900" height="250" rx="14" fill="#FFFFFF" '
             f'stroke="{TXT}" stroke-width="3"/>')
    b.append(text(750, 88, "Calls of every sample (cnvkit_call)", 30, 700))
    b.append(text(750, 192, "FACETS purity, ploidy, LOH [optional]\n"
                            "sample_data annotations [optional]\nmutations (maf) [optional]", 28, 500, color=SUB))
    def big_arrow(y):
        return (f'<path d="M 720 {y} L 780 {y} L 780 {y + 34} L 812 {y + 34} L 750 {y + 80} '
                f'L 688 {y + 34} L 720 {y + 34} z" fill="#A7ADB7"/>')
    b.append(big_arrow(305))
    b.append(text(60, 420, "1", 34, 800, "start", POINT))
    b.append(band(400, 250, "#E3ECF7", "Scores per sample",
                  ["fraction of genome altered (FGA)", "LOH fraction · purity · ploidy · WGD",
                   "CNVkit – FACETS agreement", "chromosome-arm calls"]))
    b.append(big_arrow(665))
    b.append(text(60, 780, "2", 34, 800, "start", POINT))
    b.append(band(760, 300, "#ECE8E1", "Region profiles across samples",
                  ["gene × sample calls (oncoprint)", "gain / loss frequency\nalong the genome",
                   "cohort heatmap (genome bins)", "sample similarity\n(clustering)"]))
    b.append(big_arrow(1075))
    b.append(text(60, 1190, "3", 34, 800, "start", POINT))
    b.append(band(1170, 140, "#E2EEE6", "Report and export", [], cols=1))
    b.append(text(750, 1268, "HTML report · SEG for IGV · GISTIC2 input", 28, 500))
    return svg(W, H, "\n".join(b))


FIGURES = {
    "cnvkit_reference": cnvkit_reference,
    "cnvkit_call": cnvkit_call,
    "cnv_facets": cnv_facets,
    "cnv_summary": cnv_summary,
}


if __name__ == "__main__":
    import sys
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    for name, fn in FIGURES.items():
        path = out / f"{name}_concept.svg"
        path.write_text(fn(), encoding="utf-8")
        print(path)
