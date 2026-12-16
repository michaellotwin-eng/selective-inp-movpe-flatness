"""Optional regeneration from the author-hosted source PDF, using pypdfium2."""
from pathlib import Path
import sys, csv, hashlib
from statistics import mean
import pypdfium2 as p
from ctypes import c_uint,c_float,byref
pdf=Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=="76a65100acc00a7b0db543cd46323dcff46f1d149572fbfd41af5ac4851e3118"
d=p.PdfDocument(pdf);pg=d[1]
rows=[]
for o in pg.get_objects():
 if o.type!=2 or o.get_bounds()[0]<310 or o.get_bounds()[1]<250:continue
 a=[c_uint() for i in range(4)]
 p.raw.FPDFPageObj_GetStrokeColor(o,*map(byref,a))
 col=tuple(k.value for k in a)
 pts=[]
 for j in range(p.raw.FPDFPath_CountSegments(o)):
    seg=p.raw.FPDFPath_GetPathSegment(o,j)
    x,y=c_float(),c_float()
    p.raw.FPDFPathSegment_GetPoint(seg,byref(x),byref(y))
    pts.append(o.get_matrix().on_point(x.value,y.value))
 if col[:3] not in [(0,255,0),(0,0,255)]:continue
 if len(pts)%4: continue
 width,n,symbol=(80,4,"green_x") if col[1] else (120,8,"blue_star")
 assert len(pts)%n==0
 for k in range(0,len(pts),n):
    px,py=map(mean,zip(*pts[k:k+n]))
    x=(px-442.523)*300/(532.806-352.316)
    R=(py-265.314)*4/(437.651-265.314)
    if abs(x)<=20:
        rows.append([width,round(x,4),round(R,5),round(px,5),round(py,5),symbol,
                    "calibration" if width==80 else "holdout",40,590,50,700,1.5,1.25,0.02,
                    "10.1016/j.jcrysgro.2008.07.095","4796","2b",
                    "resolved" if abs(x)<18 else "rim_excluded"])
with Path(__file__).with_name("profiles.csv").open("w",newline="",encoding="utf8") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow("mask_um x_um R pdf_x_pt pdf_y_pt marker split opening_um T_C pressure_mbar field_nm optical_resolution_um marker_halfwidth_um marker_halfheight_R doi page figure region".split())
    w.writerows(sorted(rows))
