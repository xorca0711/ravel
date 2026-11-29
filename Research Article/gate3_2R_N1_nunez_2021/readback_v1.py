"""Transcribe visible published summaries at the original JPEG resolution."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
# Pixel centers manually read in the full PMC Figure 5 JPEG (953 x 1050).
# Endpoints and tick centers define a separate linear transform for each panel.
panels = {
    "DYNC2LI1": ("5F", 77, 230, 767, 654, 80,
                 [(61,764),(85,667),(103,679),(121,679),(139,678),(158,678),
                  (176,682),(194,686),(212,688),(230,689)],
                 [(85,746),(158,767),(176,766),(194,767)]),
    "LAMP2": ("5G", 289, 442, 767, 654, 100,
              [(274,766),(298,669),(316,669),(334,683),(352,683),(370,686),
               (389,688),(407,688),(425,685),(442,692)],
              [(298,747),(316,749),(334,762),(352,766),(370,765),(388,767)]),
    "MYL6": ("5H", 499, 653, 767, 654, 80,
             [(484,767),(508,674),(526,705),(544,728),(562,743),(580,749),
              (599,754),(617,758),(635,760),(653,762)],
             [(508,763),(599,767),(617,767)]),
}
fig, axes = plt.subplots(1,3,figsize=(12,3.4),sharey=True,layout="constrained")
with (out/"trajectory_readback.tsv").open("w") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["locus","panel","arm","x_px","y_px","approx_day","approx_mean_percent"])
    for ax, (gene, (panel, x5, x30, y0, ymax, value, active, mutant)) in zip(axes,panels.items(),strict=True):
        for arm, coords, color in [("Active",active,"#126d86"),("Mutant",mutant,"#686868")]:
            xs, ys = [], []
            for x,y in coords:
                day = 5 + (x-x5)*25/(x30-x5)
                percent = (y0-y)*value/(y0-ymax)
                w.writerow([gene,panel,arm,x,y,round(day,1),round(percent,1)])
                xs.append(day); ys.append(percent)
            ax.plot(xs,ys,marker="o",lw=1 if arm=="Active" else 0,color=color,label=arm)
        ax.set_title(gene); ax.set_xlabel("Approx. day after transfection")
        ax.set_xlim(0,32); ax.set_ylim(-3,100)
    axes[0].set_ylabel("Approx. published mean off (%)")
    axes[-1].legend(frameon=False)
fig.suptitle("Published-panel readback · Fig. 5F–H")
fig.savefig(out/"trajectory_readback.png",dpi=180)

fig,ax=plt.subplots(figsize=(6,2.6),layout="constrained")
with (out/"clone_readback.tsv").open("w") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["locus","panel","time","reported_initially_silent","reported_still_silent"])
    data=[("CLTA","1L","15 months",39,38),("DYNC2LI1","5I","day 50",33,33)]
    for i,row in enumerate(data):
        w.writerow(row)
        gene, _, day, den, off = row
        ax.barh(i,off,color="#126d86")
        ax.barh(i,den-off,left=off,color="#b84923")
        ax.text(den+.5,i,f"{off}/{den}",va="center")
    ax.set_yticks([0,1],[f"{g} · {d}" for g,_,d,_,_ in data])
    ax.set_xlim(0,44); ax.invert_yaxis()
    ax.set_xlabel("Initially silent clones reported")
    ax.set_title("Published denominators · Fig. 1L and 5I")
fig.savefig(out/"clone_readback.png",dpi=180)

# Fig. 7C linear scale 0–100 at y=224–54; Fig. 7G 0–40 at y=522–361.
# Fig. 5D 0–80 at y=329–188. Read bar tops, not the error bar tips.
rows=[
 ("7C","CD81","day -3","iPSC",61,224,54,100),
 ("7C","CD81","day 0","iPSC",59,224,54,100),
 ("7C","CD81","day 0","Neuron protocol",81,224,54,100),
 ("7C","CD81","day 8","iPSC",75,224,54,100),
 ("7C","CD81","day 8","Neuron protocol",75,224,54,100),
 ("7G","MAPT/Tau","day 10","NT",513,522,361,40),
 ("7G","MAPT/Tau","day 10","Targeting",405,522,361,40),
 ("5D","DYNC2LI1","day 14","NT",305,329,188,80),
 ("5D","DYNC2LI1","day 14","TETv4 targeting",209,329,188,80),
 ("5D","LAMP2","day 14","NT",325,329,188,80),
 ("5D","LAMP2","day 14","TETv4 targeting",205,329,188,80),
]
with (out/"endpoint_readback.tsv").open("w") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["panel","locus","time","arm","bar_top_px","zero_px","top_tick_px","top_tick_percent","approx_percent"])
    for panel,gene,time,arm,y,z,t,percent in rows:
        w.writerow([panel,gene,time,arm,y,z,t,percent,round((z-y)*percent/(z-t),1)])
