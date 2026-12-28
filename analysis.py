"""DSA210 Erasmus spending analysis. Uses private, owner-controlled Akbank CSV only."""
from pathlib import Path
from datetime import date, timedelta
from collections import defaultdict
import csv, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu

ROOT=Path(__file__).parent
DATA=ROOT/"private_data"/"transactions_private.csv"
FIG=ROOT/"figures"
FIG.mkdir(exist_ok=True)
START, END=date(2026,2,18), date(2026,6,28)
UNCERTAIN={"Other card purchases","Other / unclear outflow"}
def save(name):
    plt.tight_layout()
    plt.savefig(FIG/name, bbox_inches="tight")
    plt.close()

def main():
    if not DATA.exists():
        raise FileNotFoundError("Private data is not published. Put owner-only CSV in private_data/transactions_private.csv")
    with DATA.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
    ids=[r["transaction_id"] for r in rows]
    if len(set(ids))!=len(ids): raise ValueError("Duplicate transaction IDs")
    for r in rows:
        r["date"]=date.fromisoformat(r["date"])
        r["amount_try"]=float(r["amount_try"])
    academic=[r for r in rows if START<=r["date"]<=END]
    included=[r for r in academic if r["analysis_status"]=="Include" and r["amount_try"]<0]
    fee=[r for r in included if r["category"]=="Banking fees / FX taxes"]
    exp=[r for r in included if r["category"]!="Banking fees / FX taxes"]
    daily=defaultdict(float); monthly=defaultdict(float); cats=defaultdict(float)
    for r in exp:
        v=-r["amount_try"]; daily[r["date"]]+=v
        monthly[r["date"].strftime("%Y-%m")]+=v
        cats[r["category"]]+=v
    days=[START+timedelta(days=i) for i in range((END-START).days+1)]
    wd=np.array([daily[d] for d in days if d.weekday()<5])
    we=np.array([daily[d] for d in days if d.weekday()>=5])
    obs=float(we.mean()-wd.mean())
    rng=np.random.default_rng(210); combined=np.r_[wd,we]; n=len(wd)
    perm=np.array([np.mean((p:=rng.permutation(combined))[n:])-np.mean(p[:n]) for _ in range(10000)])
    pvalue=float((sum(abs(perm)>=abs(obs))+1)/10001)
    boots=np.array([rng.choice(we,len(we),replace=True).mean()-rng.choice(wd,len(wd),replace=True).mean() for _ in range(10000)])
    meals=[r for r in exp if r["category"]=="Restaurants & cafés" and r["transaction_type"]=="Card / purchase"]
    def share(threshold): return sum(round(-r["amount_try"]/2,2) for r in meals if -r["amount_try"]>threshold)
    proxy=share(1000)
    total=sum(cats.values())
    summary={
      "records_all":len(rows),"records_academic":len(academic),
      "expense_transaction_count":len(exp),"fee_rows":len(fee),
      "expense_total_try_provisional":round(total,2),
      "uncertain_category_share_pct":round(100*sum(cats.get(k,0) for k in UNCERTAIN)/total,2),
      "weekday_mean_per_calendar_day_try":round(float(wd.mean()),2),
      "weekend_mean_per_calendar_day_try":round(float(we.mean()),2),
      "two_sided_permutation_p":round(pvalue,4),
      "bootstrap_95_ci":np.percentile(boots,[2.5,97.5]).round(2).tolist(),
      "mann_whitney_two_sided_p":float(mannwhitneyu(wd,we,alternative="two-sided").pvalue),
      "monthly_totals_try":dict(sorted((k,round(v,2)) for k,v in monthly.items())),
      "category_totals_try":dict(sorted(((k,round(v,2)) for k,v in cats.items()),key=lambda x:-x[1])),
      "shared_meal_scenario":{"source":"Own Akbank only","threshold_try_exclusive":1000,
          "matching_own_restaurant_bills":sum(-r["amount_try"]>1000 for r in meals),
          "friend_consumption_proxy_try":round(proxy,2),
          "not_a_verified_debt_payment":True},
      "sensitivity":{str(t):round(share(t),2) for t in [0,500,1000,1500,2000]}
    }
    plt.figure(figsize=(9,4)); plt.bar(list(monthly),list(monthly.values()))
    plt.title("Nominal recorded spending by month"); plt.ylabel("TRY");save("01_monthly_spending.svg")
    plt.figure(figsize=(7,4));plt.boxplot([wd,we],tick_labels=["Weekdays","Weekends"])
    plt.title("Daily spending incl. zero-spend days");plt.ylabel("TRY");save("02_weekday_weekend_boxplot.svg")
    ks=sorted(cats,key=lambda k:cats[k]);plt.figure(figsize=(10,6));plt.barh(ks,[cats[k] for k in ks])
    plt.title("Categories (uncertainty retained)");plt.xlabel("TRY");save("03_category_totals.svg")
    plt.figure(figsize=(10,4));plt.plot(days,[daily[d] for d in days]);plt.title("Daily recorded spending")
    plt.ylabel("TRY");plt.gcf().autofmt_xdate();save("04_daily_spending.svg")
    plt.figure(figsize=(9,4));name=["Restaurants & cafés","Shared meal proxy"];x=np.arange(2)
    plt.bar(x-.2,[cats.get("Restaurants & cafés",0),0],.4,label="Recorded")
    plt.bar(x+.2,[cats.get("Restaurants & cafés",0)-proxy,proxy],.4,label="Attributed")
    plt.xticks(x,name);plt.legend();plt.title("1,000 TRY shared-meal scenario");save("05_meal_allocation_scenario.svg")
    t=[0,500,1000,1500,2000];plt.figure(figsize=(8,4))
    plt.plot(t,[share(v) for v in t],marker="o");plt.xlabel("Threshold (TRY)")
    plt.ylabel("Proxy friend share (TRY)");plt.title("Sensitivity to threshold");save("06_threshold_sensitivity.svg")
    (ROOT/"results_summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False))
    print(json.dumps(summary,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
