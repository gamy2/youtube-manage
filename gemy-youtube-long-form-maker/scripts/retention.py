"""Map YouTube Analytics API segments from a single video to its FINAL edit. No network."""
import argparse
import csv
import json
import sys
from statistics import median
from pathlib import Path

sys.dont_write_bytecode = True
from film import need, number, save

def suggestions(rows):
    """Conservative editorial triage of six observed adjacent bins. No imputation."""
    declines=[]
    valid=0
    for i in range(3,len(rows)-2):
        block=rows[i-3:i+3]
        values=[row["watch_ratio"] for row in block]
        if block[-1]["bin"]-block[0]["bin"]!=5 or None in values:
            continue
        valid+=1
        left,right=values[:3],values[3:]
        if min(left)<=max(right):
            continue
        gap=round(100*(left[-1]-right[0]),5)
        steps=[round(100*abs(values[k]-values[k+1]),5) for k in (0,1,3,4)]
        if round(100*(min(left)-max(right)),5)<=max(steps):
            continue
        slope=median(steps)
        score=round(min(gap-slope,100*(median(left)-median(right))-3*slope),3)
        if score>0:
            declines.append(dict(bin=block[3]["bin"],observed_change_pp=-gap,priority_score=score,
                review_seconds=[block[0]["start"],block[-1]["end_exclusive"]],
                shot_numbers=sorted({s for row in block for s in row["shot_numbers"]})))
    return dict(eligible_windows=valid,possible_windows=95,
                method="Local editorial heuristic. Check surrounding scenes and source data before forming hypotheses.",
                review_queue=sorted(declines,key=lambda x:-x["priority_score"]))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan",type=Path)
    parser.add_argument("csv",type=Path)
    parser.add_argument("out",type=Path)
    a = parser.parse_args()
    p = json.loads(a.plan.read_text(encoding="utf-8-sig"))
    length = number(p["seconds"])
    shots = p["shots"]
    starts = [number(s["start"]) for s in shots]+[length]
    need(shots and starts[0]==0 and all(x<y for x,y in zip(starts,starts[1:])),"Check shot times")
    last,prev,rows = 0,None,[]
    with a.csv.open(encoding="utf-8-sig",newline="") as f:
        for record in csv.DictReader(f):
            ratio = number(float(record["elapsedVideoTimeRatio"]))
            k = round(ratio*100)
            need(last<k<=100 and abs(k-ratio*100)<1e-6,"Expected unique ascending 0.01 to 1.00 segment ends")
            raw = record["audienceWatchRatio"]
            current = number(float(raw)) if raw and raw.strip().lower() not in ("","null","na") else None
            change = round((current-prev)*100,3) if k==last+1 and prev is not None and current is not None else None
            start,end = (k-1)*length/100,k*length/100
            matching = [i+1 for i,(x,y) in enumerate(zip(starts,starts[1:])) if x<end and y>start]
            rows.append(dict(bin=k,start=round(start,4),end_exclusive=round(end,4),shot_numbers=matching,
                             watch_ratio=current,change_pp_vs_previous=change))
            prev,last = current,k
    need(rows,"CSV contains no data")
    save(a.out,dict(seconds=length,bin_seconds=length/100,bins_supplied=len(rows),
         bins_with_data=sum(r["watch_ratio"] is not None for r in rows),intervals=rows,
         triage=suggestions(rows)))
    print(f"{len(rows)} bins. Review adjacent scenes and exposure before interpreting changes.")

if __name__=="__main__":
    try:
        main()
    except (ValueError,KeyError,TypeError,OSError) as e:
        sys.exit(str(e))
