#!/usr/bin/env python3
"""Result tables of the CNV modules drawn as figures for the portal.

cnvkit_reference and cnv_facets write some results only as TSV; the portal shows
them as table images (CLOSHA_Figure_Guide_v1.md 3.2: a TSV result is drawn as a
table, with its file name). Values are copied from the files unchanged (numbers
rounded for display only).

Usage:
    python3 make_result_tables.py <normal_qc.tsv> <facets_summary.tsv> [out_dir]
Writes cnvkit_reference_result_1.svg and cnv_facets_result_4.svg (out_dir: this
folder). PNG: render with cairosvg and the Pretendard font, 1500 px wide x2.
"""
import csv
import sys
from pathlib import Path

FONT = "Pretendard, 'Noto Sans KR', sans-serif"
TXT, SUB, HEAD, ALERT, FLAG = "#222222", "#3A3A3A", "#EEF0F3", "#C0392B", "#B9770E"
W = 1500


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=26, weight=500, anchor="start", color=TXT):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" '
            f'dominant-baseline="central">{esc(s)}</text>')


def table(title, cols, rows, colour=None):
    """cols: (header, key, width weight, align 'l'/'r', formatter)."""
    row_h, top = 54, 96
    h = top + row_h * (len(rows) + 1) + 30
    total = sum(c[2] for c in cols)
    x0, x1 = 30, W - 30
    xs, x = [], x0
    for c in cols:
        w = (x1 - x0) * c[2] / total
        xs.append((x, x + w))
        x += w
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">',
           f'<rect width="{W}" height="{h}" fill="#FFFFFF"/>',
           text(x0, 46, title, 30, 700),
           f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{row_h}" rx="6" fill="{HEAD}"/>']
    for (a, b), c in zip(xs, cols):
        out.append(text(a + 14 if c[3] == "l" else b - 14, top + row_h / 2, c[0], 26, 700,
                        "start" if c[3] == "l" else "end", SUB))
    for i, r in enumerate(rows):
        y = top + row_h * (i + 1)
        out.append(f'<line x1="{x0}" y1="{y + row_h:.1f}" x2="{x1}" y2="{y + row_h:.1f}" '
                   f'stroke="#E3E6EA" stroke-width="2"/>')
        for (a, b), c in zip(xs, cols):
            v = c[4](r.get(c[1], ""), r)
            col = colour(c[1], r) if colour else TXT
            out.append(text(a + 14 if c[3] == "l" else b - 14, y + row_h / 2, v, 26, 500,
                            "start" if c[3] == "l" else "end", col))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def num(fmt):
    def f(v, _r):
        try:
            out = format(float(v), fmt)
            return out[1:] if out.startswith("-") and float(out) == 0 else out
        except ValueError:
            return v
    return f


def same(v, _r):
    return v


def read(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def main():
    qc_path, facets_path = sys.argv[1], sys.argv[2]
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).resolve().parent

    qc = read(qc_path)
    cols = [("NormalID", "NormalID", 1.3, "l", same), ("Bins", "Bins", 1.2, "r", lambda v, r: f"{int(v):,}"),
            ("MAD", "MAD", 1, "r", num(".3f")), ("IQR", "IQR", 1, "r", num(".3f")),
            ("SD", "SD", 1, "r", num(".3f")), ("Status", "Status", 1, "l", same)]
    (out / "cnvkit_reference_result_1.svg").write_text(
        table("Noise of the normal samples (03_qc/normal_qc.tsv)", cols, qc), encoding="utf-8")

    fs = read(facets_path)
    for r in fs:
        r["Flag"] = "Low purity" if "low purity" in r.get("Emflags", "").lower() else ""

    def colour(key, r):
        if key == "Status" and r["Status"] != "ok":
            return ALERT
        if key == "Flag" and r["Flag"]:
            return FLAG
        return TXT
    cols = [("SampleID", "SampleID", 1.15, "l", same), ("Status", "Status", 1.35, "l", same),
            ("Purity", "Purity", 1, "r", num(".2f")), ("Ploidy", "Ploidy", 1, "r", num(".2f")),
            ("DipLogR", "DipLogR", 1.1, "r", num(".2f")), ("HetSNPs", "HetSNPs", 1.15, "r",
                                                            lambda v, r: f"{int(v):,}"),
            ("LOH", "LOH_fraction", 0.9, "r", num(".2f")), ("FGA", "FGA", 0.9, "r", num(".2f")),
            ("WGD", "WGD", 0.8, "l", same), ("Emflags", "Flag", 1.35, "l", same)]
    (out / "cnv_facets_result_4.svg").write_text(
        table("FACETS fit per sample (04_summary/facets_summary.tsv)", cols, fs, colour), encoding="utf-8")


if __name__ == "__main__":
    main()
