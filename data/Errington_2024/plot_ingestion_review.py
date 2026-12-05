"""Reproduce separate maps of measured frost depth and T1 absence limits."""

import csv
from collections import defaultdict
from pathlib import Path
from statistics import median

import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent


def main():
    with (HERE / "processing_audit.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    groups = defaultdict(list)
    for r in rows:
        groups[(r["lon"], r["lat"])].append(r)
    summaries = []
    for (lon, lat), records in sorted(groups.items()):
        depths = [float(r["frostd"]) for r in records if r["decision"] == "retained_presence"]
        limits = [float(r["probed"]) for r in records if r["decision"] == "retained_bounded_absence"]
        summaries.append({"lon":lon,"lat":lat,"site_ids":";".join(sorted({r["site"] for r in records})),
                          "all_audited_n":len(records),"retained_ice_detections_n":len(depths),
                          "median_frost_depth_cm":median(depths) if depths else "",
                          "retained_T1_CS_nondetections_n":len(limits),
                          "median_T1_CS_obs_limit_cm":median(limits) if limits else ""})
    with (HERE / "review_plot_data.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,list(summaries[0]),lineterminator="\n")
        w.writeheader(); w.writerows(summaries)
    xs=[float(r["lon"]) for r in summaries]; ys=[float(r["lat"]) for r in summaries]
    xmin,xmax=min(xs),max(xs); ymin,ymax=min(ys),max(ys)
    xpad=max((xmax-xmin)*.06,.15); ypad=max((ymax-ymin)*.06,.15)
    fig, axes = plt.subplots(1,2,figsize=(13.2,8.3),sharex=True,sharey=True)
    fig.subplots_adjust(left=.075,right=.90,top=.86,bottom=.17,wspace=.15)
    fig.suptitle("Mackenzie Valley deferred coordinate evidence",fontsize=16,y=.96)
    fig.text(.075,.915,"17 sites · 18 transects · 278 audited quadrats · 157 deferred; 0 build-eligible",fontsize=10)
    fig.text(.075,.89,"Campaign years 2007–08 and 2017–18; representative dates assigned to September 1.",fontsize=9)
    specs=[("median_frost_depth_cm","retained_ice_detections_n","Median measured seasonal frost depth (cm)","viridis",11.5,139),
           ("median_T1_CS_obs_limit_cm","retained_T1_CS_nondetections_n","Median measured T1 non-detection limit (cm)","cividis",117,500)]
    for ax,(field,countfield,label,cmap,vmin,vmax) in zip(axes,specs,strict=True):
        vals=[float(r[field]) if r[field] else float("nan") for r in summaries]
        counts=[int(r[countfield]) for r in summaries]
        sizes=[48+14*n for n in counts]
        ax.scatter(xs,ys,color="#d4d8dc",s=48,edgecolors="#1d2935",linewidths=.65,zorder=2)
        present=[i for i,v in enumerate(vals) if v==v]
        dots=ax.scatter([xs[i] for i in present],[ys[i] for i in present],c=[vals[i] for i in present],
                        s=[sizes[i] for i in present],cmap=cmap,vmin=vmin,vmax=vmax,
                        edgecolors="#1d2935",linewidths=.65,zorder=3)
        offsets=[(4,4),(4,-10),(-27,5),(-27,-10),(5,10),(-28,10),(7,-2),(-32,-2)]
        for i,(r,x,y) in enumerate(zip(summaries,xs,ys,strict=True)):
            ax.annotate(r["site_ids"],(x,y),xytext=offsets[i%len(offsets)],textcoords="offset points",fontsize=6.6,zorder=4)
        ax.set_xlim(xmin-xpad,xmax+xpad); ax.set_ylim(ymin-ypad,ymax+ypad)
        ax.set_xlabel("Longitude (decimal degrees; west negative)")
        ax.set_title("Ice endpoint detections" if field=="median_frost_depth_cm" else "T1 mineral endpoints in collapse scars")
        ax.grid(alpha=.24); ax.set_axisbelow(True)
        cb=fig.colorbar(dots,ax=ax,fraction=.045,pad=.035); cb.set_label(label)
    axes[0].set_ylabel("Latitude (decimal degrees north)")
    fig.text(.075,.085,"Colors and sizes summarize retained observations at source transect coordinates; repeated quadrats share coordinates.",fontsize=9)
    fig.text(.075,.06,"Frost depth and observation limit are distinct panels. Sites without retained observations in a panel are gray.",fontsize=9)
    fig.savefig(HERE/"errington_2024_review.png",dpi=180,facecolor="white")
    plt.close(fig)


if __name__=="__main__": main()
