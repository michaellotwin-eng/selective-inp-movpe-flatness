"""Render a one-page recommendation from the saved model results."""
from pathlib import Path
import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parent
with (root/"results/metrics.csv").open(encoding="utf8") as f:
    data=[r for r in csv.DictReader(f) if r["mask_um"]=="120"]
c=Canvas(str(root/"recommendation.pdf"),pagesize=(612,792),invariant=1)
c.setTitle("Selective InP growth | Window flatness")
ink,teal,gray="#142E45","#006B62","#425970"
def line(x,y,s,size=11,font="Helvetica",color=ink):
    assert c.stringWidth(s,font,size)<=575-x,s
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    c.drawString(x,y,s)
def para(y,title,s):
    line(42,y,title,12,"Helvetica-Bold",teal)
    y-=19
    for t in simpleSplit(s,"Helvetica",11,526):
        line(42,y,t)
        y-=15
    return y-14

line(42,755,"SELECTIVE MOVPE     /     InP                                           PROCESS RECOMMENDATION",10,"Helvetica-Bold",teal)
line(42,716,"Verify the mask edges before changing width",23,"Helvetica-Bold")
y=para(684,"Use diffusion for mean thickness screening only",
    "At 590 °C and 50 mbar, the 80 µm stripe profile gives an effective D/k of 83.6 µm for a 500 µm gas domain. With the 40 µm opening fixed, transfer to 120 µm stripes underpredicts mean thickness by 17 nm. The model also underpredicts the pooled rise from center to edge by 61 nm, exceeding the proposed 35 nm screening tolerance.")
y-=6
c.setFillColor(HexColor("#E8F3F3"))
c.rect(42,y-64,528,83,stroke=0,fill=1)
rows=[["120 µm stripes","Mean R","Mean nm","Rise nm","Left / right nm","RMSE nm"]]
for r in data:
    nums=[float(r[k]) for k in ("mean_R","mean_nm","pooled_delta_nm","left_delta_nm","right_delta_nm","rmse_nm")]
    a,b,d,l,h,err=nums
    rows.append([{"OIM":"Optical data","uniform":"Flat baseline","diffusion":"Diffusion"}[r["series"]],f"{a:.3f}",f"{b:.0f}",f"{d:.0f}",f"{l:.0f} / {h:.0f}",f"{err:.1f}" if r["series"]!="OIM" else "-"])
for j,row in enumerate(rows):
    for x,t in zip([50,171,243,320,395,498],row):
        line(x,y-18*j,t,10,"Helvetica-Bold" if not j else "Helvetica")
line(42,y-79,"Nine 4 µm bands across the central 36 µm. Thickness equivalents use the 700 nm field stack.",9.6,"Helvetica",gray)
y=para(y-105,"The discrepancy depends on position",
    "At the published origin, the right band lies 114 nm above prediction. Its rise relative to center exceeds prediction by 119 nm. Shifting both profiles by +1.5 µm reduces pooled rise from 126 to 89 nm and the model passes the screen. This shift is a stress test at the optical resolution scale. No offset was fitted. The optical method cannot establish peak thickness at the dielectric boundary.")
y=para(y,"The assumed gas domain matters",
    "Halving the 0.25 µm grid changes predicted band values by less than 0.01 nm. Changing top height from 250 to 1000 µm at fixed kinetics moves the held-out mean from 1.79 to 1.97 times field growth. Recalibrating on the 80 µm case narrows that span to 1.88-1.93. A symmetric domain cannot generate unequal left and right rises.")
y=para(y,"Next measurement and decision",
    "Repeat the 120 µm stripe case at the same process settings. Acquire a high-resolution surface profile through both stripes and the opening, extending into unmasked field on both sides. Register the trace to measured edges and subtract the dielectric step. Reverse scan direction to check tracking artifacts. Localized residual peaks favor missing edge physics. Broad errors that continue into the outer field favor a transport boundary problem. Retain the 80 µm pattern as a reference until this distinction is resolved.")
assert y>40,y
line(42,37,"Dupuis et al., Journal of Crystal Growth 310 (2008), 4795-4798. Fig. 2b and pp. 4796-4797.",9.5,"Helvetica",gray)
c.linkURL("https://doi.org/10.1016/j.jcrysgro.2008.07.095",(42,32,560,49))
c.save()
