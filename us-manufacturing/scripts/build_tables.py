"""Builds data/*.csv from figures pulled from the Webull market-data API on 2026-12-01.
All inputs are hard-coded below (copied from API responses) so the tables can be rebuilt offline.
Run: python3 scripts/build_tables.py   (from the us-manufacturing folder)"""
import csv, statistics as st, os
os.makedirs("data", exist_ok=True)

# closes: Nov 13, Nov 20, Nov 23, Nov 30 (daily bars, Webull; dividend-adjusted but window too short to matter)
closes = {
 "ETN":(352.97,311.33,336.34,330.46),"GE":(331.81,309.62,321.26,331.70),"RTX":(197.83,190.17,194.77,199.02),
 "GEV":(803.13,699.33,756.71,776.26),"CAT":(600.20,510.45,547.04,572.28),"ROK":(401.01,361.93,382.47,395.68),
 "EMR":(166.38,150.93,158.31,162.72),"MU":(778.31,594.51,707.70,690.46),
 "NVDA":(162.85,125.53,165.05,152.55),"SOXX":(149.30,123.40,140.22,137.91),"VOO":(693.38,635.54,663.91,672.84),
 "XLI":(168.78,156.37,162.47,166.95),"VIS":(324.07,299.47,311.72,320.01),"ITA":(71.51,66.17,68.48,71.19),
 "PAVE":(53.13,49.04,51.39,52.52),"GRID":(160.29,145.44,154.34,156.36),"SHLD":(59.80,55.34,56.97,60.24),
 "ROBO":(72.11,62.56,66.71,68.85),"AIRR":(97.07,86.72,91.12,93.30),"MADE":(33.2757,30.26,32.03,33.0066)}
with open("data/nov2026_selloff.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","close_nov13","close_nov20","close_nov23","close_nov30","week_nov13_to_nov20_pct","squeeze_nov20_to_nov23_pct","nov13_to_nov30_pct"])
    for t,(a,b,c,d) in closes.items():
        w.writerow([t,a,b,c,d,round((b/a-1)*100,1),round((c/b-1)*100,1),round((d/a-1)*100,1)])

# stocks: price (Dec 1 intraday snapshot), Webull eps_ttm, 2026E EPS (3-4 actual quarters + Webull next-quarter estimate), 52w high, revenue growth
S = [ # ticker, name, bucket, price, eps_ttm, eps_curFY, fy_label, hi52, rev_growth_pct, rev_basis
 ("GE","GE Aerospace","Aerospace/defense",335.96,8.6674,1.806+2.264+2.198+2.332,"CY2026E",388.25,15.9,"Q3'26 y/y"),
 ("RTX","RTX","Aerospace/defense",200.16,1.508867+1.567033+1.888020+1.191333,1.509+1.567+1.888+1.528,"CY2026E",225.56,11.1,"Q3'26 y/y"),
 ("GEV","GE Vernova","Electrical equipment/grid",790.01,None,None,"n/a",1195.24,26.8,"Q3'26 y/y"),
 ("ETN","Eaton","Electrical equipment/grid",347.55,2.905+2.225+2.108+2.767,2.225+2.108+2.767+3.419,"CY2026E",476.54,28.0,"Q3'26 y/y"),
 ("CAT","Caterpillar","Machinery",590.66,5.122+5.472+7.769+7.132,5.472+7.769+7.132+6.502,"CY2026E",1068.93,17.3,"Q3'26 y/y"),
 ("ROK","Rockwell Automation","Automation",407.93,12.5446,12.5446,"FY2026 (Sep) actual",494.05,7.8,"FY26 y/y"),
 ("EMR","Emerson","Automation",168.08,4.7918,4.7918,"FY2026 (Sep) actual",171.39,5.4,"FY26 y/y"),
 ("MU","Micron","Domestic semis (memory)",720.26,74.3386,74.3386,"FY2026 (Aug) actual",1254.61,256.4,"FY26 y/y"),
]
# GEV: trailing GAAP EPS 38.16 includes a ~$4.3B gain and a $2.6B tax benefit; core EPS is OUR approximation (see README)
gev_core = {"Q4'25":3.04,"Q1'26":2.35,"Q2'26":2.474,"Q3'26":4.817}
gev_core_ttm = sum(gev_core.values()); gev_core_26e = 2.35+2.474+4.817+6.953
hist = { # year-end (Dec) dividend-adjusted close / annual diluted EPS, 2021-2025. Webull; approximate.
 "ETN":([160.14,148.64,232.21,323.96,314.90],[5.34,6.14,8.02,9.50,10.45]),
 "CAT":([190.30,225.69,284.26,354.35,568.04],[11.83,12.64,20.12,22.05,18.81]),
 "RTX":([77.46,92.96,79.54,111.96,180.75],[2.56,3.50,2.23,3.55,4.96]),
 "ROK":([320.80,241.32,295.94,277.50,383.96],[11.58,7.96,11.95,8.28,7.67]),
 "EMR":([84.36,89.20,92.55,120.06,130.77],[2.31,3.16,3.95,2.83,3.99]),
 "MU": ([91.04,49.23,84.64,83.82,285.20],[5.14,7.74,-5.34,0.70,7.59])}
med={}
with open("data/pe_history.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","pe_2021","pe_2022","pe_2023","pe_2024","pe_2025","median_meaningful","note"])
    for t,(p,e) in hist.items():
        pe=[round(a/b,1) if b>0 else None for a,b in zip(p,e)]
        ok=[x for x in pe if x and x<60]; med[t]=round(st.median(ok),1) if ok else None
        w.writerow([t]+[x if x else "neg" for x in pe]+[med[t],"year-end adj close / FY diluted EPS; fiscal-year mismatch for ROK/EMR/MU"])
    for t in ("GE","GEV"): w.writerow([t,"","","","","","","n/a: 2021 reverse split, 2023-24 spin-offs (Healthcare, Vernova) make history non-comparable; GEV listed Apr 2024"])
with open("data/stocks.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["ticker","name","bucket","price_dec1","trailing_pe","current_fy_pe","fy_basis","own_median_pe_2021_25","trailing_vs_own_median_pct","rev_growth_pct","rev_basis","pct_below_52w_high","nov13_nov20_pct","nov20_nov23_pct"])
    for t,n,b,p,ett,efy,lab,hi,rg,rb in S:
        if t=="GEV": tp=round(p/gev_core_ttm,1); fp=round(p/gev_core_26e,1); lab="CY2026E core (our estimate)"
        else: tp=round(p/ett,1); fp=round(p/efy,1)
        m=med.get(t); vs=round((tp/m-1)*100) if m else ""
        c=closes[t]
        w.writerow([t,n,b,p,tp,fp,lab,m if m else "n/a",vs,rg,rb,round((p/hi-1)*100,1),round((c[1]/c[0]-1)*100,1),round((c[2]/c[1]-1)*100,1)])
print("GEV core ttm",round(gev_core_ttm,2),"core26e",round(gev_core_26e,2))
