"""Builds data/*.csv for the robotics basket study. All inputs are hard-coded from
Webull MCP reads on 2026-12-01 (snapshots, daily bars, quarterly income statements,
consensus-EPS endpoint) plus the web sources cited in README.md. Run: python3 build_tables.py"""
import csv, os
D = os.path.join(os.path.dirname(__file__), "..", "data")

# daily closes: Nov12, Nov13, Nov20, Nov23, Nov24, Nov30, last(Dec1 intraday snapshot)
px = {
 "NVDA":(166.19,162.85,125.53,165.05,155.38,152.55,156.745),
 "TXN":(312.48,303.60,263.75,291.19,258.44,284.44,294.945),
 "ADI":(409.29,397.97,345.92,378.75,312.95,350.87,369.03),
 "TER":(263.58,249.39,204.645,233.51,213.22,236.60,245.955),
 "CGNX":(50.677,49.918,44.36,48.47,46.48,49.83,51.575),
 "OUST":(36.60,33.48,23.80,27.90,24.99,29.54,31.40),
 "VPG":(52.93,50.90,43.08,46.36,42.39,50.21,53.35),
 "ROK":(402.74,401.01,361.93,382.47,381.83,395.68,407.93),
 "SYM":(35.44,34.83,31.10,34.97,37.39,39.99,42.485),
 "FANUY":(17.26,17.20,15.25,16.32,16.33,17.12,17.49),
 "YASKY":(47.79,47.06,38.20,41.85,41.90,44.69,45.98),
 "ISRG":(439.89,443.59,399.05,416.23,434.46,428.83,421.745),
 "SOXX":(154.99,149.30,123.40,140.22,128.62,137.91,143.99),
 "VOO":(696.00,693.38,635.54,663.91,660.71,672.84,678.695),
 "BOTZ":(31.42,31.23,27.34,29.41,29.47,31.20,31.25),
 "ROBO":(72.93,72.11,62.56,66.71,65.89,68.85,70.04),
 "ROBT":(54.46,53.72,47.06,49.95,49.60,51.99,None),
 "KOID":(33.567,33.112,28.68,31.54,30.86,33.33,None),
 "HUMN":(27.19,26.84,22.73,25.06,25.13,28.08,None),
 "ARKQ":(110.27,107.90,90.91,98.46,95.79,103.10,None),
 "BOTT":(35.975,35.616,29.844,33.64,33.89,39.33,None),
 "IBOT":(60.404,60.184,53.09,56.712,55.91,57.50,None),
}
pct = lambda a,b: round((b/a-1)*100,1)
rows=[]
for s,v in px.items():
    rows.append([s, pct(v[0],v[2]), pct(v[2],v[3]), pct(v[3],v[4]), pct(v[2],v[5]), v[0],v[2],v[3],v[4],v[5]])
with open(f"{D}/selloff_squeeze.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","selloff_Nov12close_to_Nov20close_pct","squeeze_Nov20_to_Nov23_pct","Nov23_to_Nov24_pct","Nov20_to_Nov30_pct","close_Nov12","close_Nov20","close_Nov23","close_Nov24","close_Nov30"]); w.writerows(rows)

# quarterly revenue (USD mn; FANUC/Yaskawa JPY bn): last 4 quarters then prior-year 4 quarters
rev = {
 "NVDA":([68127,81615,96221,115844],[39331,44062,46743,57006]),
 "TXN":([4423,4825,5463,6055],[4007,4069,4448,4742]),
 "ADI":([3160.3,3623.5,4021.9,4373.4],[2423.2,2640.1,2880.3,3076.1]),
 "TER":([1083.3,1282.5,1329.0,1306.0],[752.9,685.7,651.8,769.2]),
 "CGNX":([252.3,268.4,291.3,313.4],[229.7,216.0,249.1,276.9]),
 "OUST":([62.2,48.6,54.6,59.3],[30.1,32.6,35.0,39.5]),
 "VPG":([80.6,84.4,83.9,85.1],[72.7,71.7,75.2,79.7]),
 "ROK":([2316,2105,2239,2313],[2035.3,1881,2001,2144]),   # Webull lags: last print Sep-26 qtr = 2,332 (see README)
 "SYM":([629.99,676.48,720.84,777.61],[486.69,549.65,592.12,618.46]),
 "FANUY":([215.7,234.5,231.0,242.7],[197.1,212.1,196.4,211.2]),
 "YASKY":([135.0,146.9,139.0,146.6],[132.1,144.0,125.6,134.6]),
 "ISRG":([2866.2,2770.8,2892.3,3048.7],[2413.5,2253.4,2440.0,2505.1]),
}
# ROK: use the Nov-5 print (FY26 8,989 vs FY25 8,342 = +7.8%) instead of lagging Webull quarters
rev["ROK"]=([2105,2239,2313,2332],[2001,2144,2316,2035.3]) 
ttm_growth={k:round((sum(a)/sum(b)-1)*100,1) for k,(a,b) in rev.items()}
ttm_growth["ROK"]=7.8

# (price, trailing PE (Webull), fwd PE proxy, op margin latest qtr %, gross margin %, note)
snap = {
 "NVDA":(156.745,16.8,13.7,65.3,74.8),
 "TXN":(294.945,38.3,28.1,47.5,64.2),
 "ADI":(369.03,36.1,30.5,42.7,69.3),
 "TER":(245.955,28.2,29.5,30.8,59.1),
 "CGNX":(51.575,36.2,32.8,32.2,70.8),
 "OUST":(31.40,None,None,-32.5,42.6),
 "VPG":(53.35,None,125.0,3.2,40.2),
 "ROK":(407.93,30.4,27.2,None,None),
 "SYM":(42.485,202.9,132.0,7.0,22.6),
 "FANUY":(17.49,25.6,None,26.0,42.3),
 "YASKY":(45.98,26.3,None,9.3,36.4),
 "ISRG":(421.745,51.0,None,19.4,67.4),
}
meta = {
 "NVDA":("Compute","Overlap with semiconductor ETFs (SOXX holds it). Physical AI revenue 'on track >$25B' for FY (call summary, unverified); no standalone robotics line since FY27 segment change","Two direct customers dominate (not verified this run)"),
 "TXN":("Components","Industrial = 33% of 2025 rev ($5.8B); robotics not broken out","No >10% customer found; >80% of revenue direct (2025 AR)"),
 "ADI":("Components","Industrial = 49% of FQ3'26 revenue; robotics not broken out","Not verified"),
 "TER":("Compute / Distribution","Robotics segment (UR + MiR) $89M of $1,083M = 8.2% in Q4'25; rest is semi test (AI compute) and product test","Robotics: one e-commerce customer >5% of segment rev (secondary); company-level not verified"),
 "CGNX":("Components & sensing","Logistics, packaging, consumer electronics, auto = ~85% of 2025 rev; robot-guidance share not broken out","Largest customer 15% of 2025 rev (~$149M), up from 10% (secondary source)"),
 "OUST":("Components & sensing","Verticals: industrial (largest in Q4'25), robotics, smart infrastructure; no % split found","2025: one customer ~21%, another ~11% (secondary summary of 10-K)"),
 "VPG":("Components & sensing","Sensors ~39% of 2023 rev; robotics share not disclosed","Not verified for 2025 (FY2017 10-K said no customer >5%)"),
 "ROK":("Distribution (automation)","Factory-automation controls/software; robotics (AMR) small and not disclosed","Not verified"),
 "SYM":("Distribution (deployment)","~100% warehouse automation","Walmart ~84% of FY25 rev; 90.5% in Jun-26 qtr (secondary); backlog ~$22.5B incl. $11.6B Exol"),
 "FANUY":("Distribution (robot maker)","FA division = 26% of Q2 sales (AJ Bell); Robot/Robomachine split not verified","Diversified (not verified)"),
 "YASKY":("Distribution (robot maker)","Robot segment JPY183.0B vs Motion Control JPY170.9B over nine months to Nov-25 (~45% of total); one aggregator says 47% FY; conflict","Diversified (not verified)"),
 "ISRG":("Reference only (medical)","100% surgical robotics, not industrial","Hospitals; diversified"),
}
with open(f"{D}/candidates.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","layer","price_2026-12-01","ttm_rev_growth_pct","trailing_pe","fwd_pe_proxy","latest_qtr_gross_margin_pct","latest_qtr_op_margin_pct","robotics_exposure_verified","customer_concentration"])
    for k,(p,t,fw,om,gm) in snap.items():
        w.writerow([k,meta[k][0],p,ttm_growth[k],t if t else "N/M",fw if fw else "n/a",gm if gm is not None else "n/a",om if om is not None else "n/a",meta[k][1],meta[k][2]])

access=[
 ["FANUY","FANUC ADR","OC (tradable)","PINL (OTC)","not fractionable, not marginable","~68k sh/day, bid/ask 17.44/17.46","Yes per instrument data; OTC trading permission may need to be enabled with the broker"],
 ["YASKY","Yaskawa ADR","OC (tradable)","PINL (OTC)","not fractionable, not marginable","~6k sh/day (thin), bid/ask 46.04/46.12","Yes per instrument data; liquidity thin, use limit orders"],
 ["FANUF","FANUC ordinary (OTC)","NT (non-tradable)","PINL","","","No"],
 ["SSNLF","Samsung ordinary (OTC)","NT (non-tradable)","PINL","","","No"],
 ["SSNGY","Samsung (OTC)","NT (non-tradable)","PINL","","","No"],
 ["ABBNY","ABB ADR","CO (liquidate only)","PINL","","","No new buys"],
 ["KYCCF","Keyence ordinary","NT (non-tradable)","PINL","","","No"],
 ["OMRNY","Omron ADR","OC (tradable)","PINL","not fractionable","","Yes (not evaluated)"],
 ["Roborock 688169","Roborock (Shanghai STAR)","Not found","n/a","","","No US ADR/OTC found; Webull MCP rejects CN/HK categories so unverifiable here"],
 ["IRBO","iShares robotics ETF","Ticker retired (now ARTY, Aug 2024)","","","","ARTY is OC but is an AI/tech fund, not robotics"],
]
with open(f"{D}/webull_access.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["symbol","name","webull_status","exchange","limits","liquidity_note","tradable_per_webull_data"]); w.writerows(access)

etfs=[
 ["BOTZ","0.68%","2016-09","2.79B (Webull)","NVDA 6.17; ISRG 10.63; Keyence 8.72; Fanuc 8.53; ABB 7.58","57.4","6.17","Developed-market cap-weighted; ~half Japan/Europe names"],
 ["ROBO","0.95%","2013-10","1.73B (Webull)","ISRG 2.43; PTC 2.07; EMR 1.83; Fanuc 1.83; ROK 1.80","18.4","<1.6 (not in top 10)","Near equal-weight; automation industrial tilt; highest fee"],
 ["ROBT","0.65%","n/a","~0.71B (Jun-26, secondary)","APPN 2.37; Ocado 2.22; Rainbow 2.13; SentinelOne 2.07; ISRG 2.07","20.1","<1.8 (not in top 10)","104 holdings; heavy software (Appian, SentinelOne, Cloudflare)"],
 ["KOID","0.79%","n/a","~0.25B (Jun-26, secondary)","Yushu 3.76; Rainbow 2.81; Keli 2.47; Tuopu 2.43; NXPI 2.42","25.7","<2.3","50 holdings; humanoid/physical AI; China A-shares"],
 ["BOTT","0.35%","n/a","~0.065B (Sep-26, secondary)","not retrieved","n/a","n/a","Small, young; holdings not verified"],
 ["IBOT","0.47%","n/a","~0.10B (Sep-26, secondary)","not retrieved","n/a","n/a","VanEck; small, holdings not verified"],
 ["HUMN","0.75%","n/a","n/a","not retrieved","n/a","n/a","Roundhill humanoid; holdings not verified"],
 ["ARKQ","0.75%","n/a","1.89B (Morningstar listing)","not retrieved","n/a","n/a","Active; autonomy/space/robotics mix"],
 ["SOXX (existing)","n/a","n/a","n/a","AMD 9.10; AVGO 8.51; NVDA 6.88; MU 6.81; INTC 6.47; TXN 5.45; ADI 4.82","61.7","6.88","TXN+ADI = 10.3% of SOXX"],
]
with open(f"{D}/etf_compare.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["etf","expense_ratio","launch","aum","top5_holdings_pct","top10_weight_pct","nvda_weight_pct","notes"]); w.writerows(etfs)

basket=[("ROK",2.0),("CGNX",2.0),("FANUY",2.0),("TER",1.5),("OUST",0.5)]  # relative units; only the share of the basket matters
with open(f"{D}/proposed_basket.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","pct_of_basket","selloff_pct","squeeze_pct"]); tot=sum(x for _,x in basket)
    for t,x in basket: w.writerow([t,round(x/tot*100,1),pct(px[t][0],px[t][2]),pct(px[t][2],px[t][3])])
    sel=sum(x*(px[t][2]/px[t][0]-1) for t,x in basket)/tot*100; sq=sum(x*(px[t][3]/px[t][2]-1) for t,x in basket)/tot*100
    w.writerow(["BASKET_weighted",100,round(sel,1),round(sq,1)])
print("basket selloff %.1f squeeze %.1f"%(sel,sq))
for r in rows: print(r[:5])
print(ttm_growth)
