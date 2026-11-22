#!/usr/bin/env python3
"""Capture target BED of the CNV example data (PRJNA1087680) on GRCh38.

The study used the IDT xGen Exome Research Panel v1.0 (key resources table of
Cell Rep Med 2026, doi:10.1016/j.xcrm.2025.102543, PMC12866091). IDT publishes
the v1.0 targets on hg19 only:
  https://sfvideo.blob.core.windows.net/sitefinity/docs/default-source/supplementary-product-info/xgen-exome-research-panel-targetsae255a1532796e2eaa53ff00001c1b3c.bed
This script lifts them to hg38 with the UCSC chain
  https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz
(pyliftover 0.4.1). A target is kept when both ends map to one hg38 primary
chromosome on the same strand and its length changes by at most 10% (or 10 bp);
the 4th column is the gene symbol from the IDT name.

Result 2026-11-22: 205,572 of 205,669 targets kept (97 dropped), 39.06 Mb,
md5 39a2aec398d04492f851f742d6957b44. Check: 99.99% of its bases lie inside the
UK Biobank GRCh38 BED of the same panel (xgen_plus_spikein.GRCh38.bed, which
adds UK Biobank spike-in probes and is therefore not used directly).
Do not use Agilent SureSelect BEDs (for example S07604624) with this data.

Usage: python3 make_xgen_v1_hg38_bed.py <idt_hg19.bed> <hg19ToHg38.over.chain.gz> <out.bed>
"""
import sys, re
from pyliftover import LiftOver
src, chain, out = sys.argv[1:4]
lo = LiftOver(chain)
kept = dropped = 0
rows = []
for line in open(src):
    if not line.strip() or line.startswith(("track", "browser", "#")):
        continue
    c, s, e, name = line.split("\t")[:4]
    s, e = int(s), int(e)
    a, b = lo.convert_coordinate(c, s), lo.convert_coordinate(c, e - 1)
    ok = a and b and len(a) == 1 and len(b) == 1 and a[0][0] == b[0][0] and a[0][2] == b[0][2]
    if ok:
        ns, ne = sorted((a[0][1], b[0][1]))
        ne += 1
        if abs((ne - ns) - (e - s)) <= max(10, 0.1 * (e - s)) and "_" not in a[0][0]:
            m = re.search(r"\(([^)]+)\)", name)
            rows.append((a[0][0], ns, ne, m.group(1) if m else name))
            kept += 1
            continue
    dropped += 1
order = {f"chr{i}": i for i in range(1, 23)} | {"chrX": 23, "chrY": 24, "chrM": 25}
rows.sort(key=lambda r: (order.get(r[0], 99), r[0], r[1], r[2]))
with open(out, "w") as fh:
    for r in rows:
        fh.write(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\n")
print(f"kept {kept}, dropped {dropped}, Mb {sum(r[2]-r[1] for r in rows)/1e6:.2f}")
