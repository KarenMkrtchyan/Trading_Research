"""Builds data/*.csv for the international-sleeve study.
Inputs are hard-coded from Webull MCP read-only calls made 2026-12-01
(get_stock_bars D bars Nov 9-30 2026, get_fund_performance end_date 2026-11-30,
get_fund_holdings top-10, get_stock_snapshot)."""
import csv, os
out = os.path.join(os.path.dirname(__file__), "..", "data")

# daily closes (Webull get_stock_bars, timespan D)
closes = {  # ticker: (Nov12, Nov13, Nov20, Nov23, Nov30)
 "VXUS":(82.66,82.64,75.38,78.25,80.08), "VEA":(69.43,69.44,63.62,65.58,67.03),
 "IXUS":(92.59,92.57,84.34,87.63,89.61), "IEFA":(96.76,96.89,89.54,91.86,93.46),
 "IEMG":(74.45,74.15,65.69,70.43,72.75), "VWO":(56.43,56.38,50.62,53.55,55.04),
 "VGK":(88.91,89.04,82.61,84.55,85.46), "EWJ":(91.47,91.76,83.43,86.90,89.93),
 "DXJ":(59.14,59.44,53.78,55.92,58.00), "INDA":(51.55,51.45,52.90,52.14,53.43),
 "EWY":(145.38,142.78,123.26,135.72,144.75), "EWT":(97.25,97.38,74.77,88.21,90.91),
 "VTI":(372.62,371.11,340.02,355.27,361.08), "SOXX":(154.99,149.30,123.40,140.22,137.91),
 "UUP":(29.42,29.50,29.62,29.78,29.83)}
pct=lambda a,b:(b/a-1)*100
with open(f"{out}/selloff_nov2026.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","close_nov13","close_nov20","close_nov23","close_nov30",
      "ret_nov13_to_nov20_pct","ret_nov20_to_nov23_pct","ret_nov13_to_nov30_pct","pct_of_selloff_recovered_by_nov30"])
    for t,(a,b,c,d,e) in closes.items():
        loss=pct(b,c); rec=(e-c)/(b-c)*100 if b!=c else ""
        w.writerow([t,b,c,d,e,round(pct(b,c),2),round(pct(c,d),2),round(pct(b,e),2),round(rec,0) if rec!="" else ""])

# Webull get_fund_performance, end_date 2026-11-30, cumulative total return % (as reported)
perf = {  # 1m,3m,6m,1y,3y,5y
 "VXUS":(-2.53,-8.01,-6.25,9.91,56.51,50.47),"VEA":(-3.20,-7.81,-5.89,11.95,59.71,57.89),
 "IXUS":(-2.65,-8.03,-6.15,10.04,57.31,50.36),"SPDW":(-3.79,-8.19,-5.95,12.06,60.04,57.28),
 "IEFA":(-2.88,-6.70,-3.30,9.02,53.00,51.45),"IEMG":(-1.70,-10.80,-11.96,11.93,60.31,40.76),
 "VWO":(-0.58,-8.58,-7.26,4.44,47.79,30.82),"SPEM":(-1.23,-9.04,-7.46,5.59,50.00,34.04),
 "ACWX":(-2.64,-7.84,-5.83,10.51,57.39,51.13),"VGK":(-2.46,-6.53,-2.80,8.02,52.01,53.73),
 "EWJ":(-2.98,-5.96,-2.74,13.04,57.32,53.13),"DXJ":(-1.13,-3.36,2.00,25.69,107.56,233.96),
 "INDA":(12.68,7.77,10.79,-1.48,17.97,21.83),"EWY":(-4.56,-20.01,-29.37,64.60,145.48,114.45),
 "EWT":(-9.78,-15.28,-10.24,49.29,128.13,110.01),"VTI":(-2.74,-4.18,-2.45,8.67,65.95,65.96)}
with open(f"{out}/performance_to_2026-11-30.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","ret_1m_pct","ret_3m_pct","ret_6m_pct","ret_1y_pct","ret_3y_cum_pct","ret_3y_annualized_pct","ret_5y_cum_pct"])
    for t,(m1,m3,m6,y1,y3,y5) in perf.items():
        w.writerow([t,m1,m3,m6,y1,y3,round(((1+y3/100)**(1/3)-1)*100,1),y5])

# Webull get_fund_holdings top-10 (share_held_pct). Cash/derivative rows flagged.
tops = {
 "VXUS":[4.02428,1.75011,1.64011,1.40685,1.35306,0.79665,0.73229,0.70858,0.69728,0.68008],
 "VEA":[2.3819,1.91551,1.8415,1.11428,1.08464,0.99687,0.94915,0.92581,0.89753,0.88147],
 "IXUS":[4.12456,1.59103,1.2911,1.16418,0.86307,0.71844,0.7159,0.70125,0.70059,0.69902],
 "IEFA":[2.11211,1.40611,1.186,1.16729,1.14778,1.14592,1.11595,0.9001,0.88664,0.83501],
 "SPDW":[1.9362,1.6114,1.53492,1.07556,0.9038,0.90032,0.89556,0.88151,0.86027,0.83357],
 "IEMG":[13.48965,5.18453,3.79447,2.28567,1.56421,1.33424,0.90167,0.87351,0.75003,0.7194],
 "VWO":[15.32611,2.92777,2.70003,2.05242,1.5271,1.02071,0.91336,0.80003,0.73906,0.72976],
 "SPEM":[13.66232,2.3804,1.91027,1.57404,1.10632,0.9906,0.96405,0.92389,0.81276,0.65851],
 "ACWX":[4.76307,1.82961,1.48228,1.34072,0.99438,0.83076,0.8173,0.81729,0.80766,0.80416],
 "VGK":[3.90666,2.21235,2.03477,1.93597,1.88811,1.79777,1.69964,1.47851,1.37897,1.23636],
 "EWJ":[4.38342,4.12742,3.29998,2.93897,2.85178,2.84521,2.50297,2.34967,2.29757,2.05091],
 "INDA":[7.09696,6.14758,5.77617,4.21798,2.54502,2.51337,2.18146,2.08842,2.0118,1.99777],
 "EWY":[21.23177,20.48156,2.68288,2.36176,2.11854,1.85998,1.7622,1.68694,1.62148,1.43285],
 "EWT":[24.06868,6.71543,3.50923,2.9079,2.70609,2.55177,2.46433,2.43555,1.93311,1.86466]}
with open(f"{out}/top10_concentration.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["ticker","top10_sum_pct_webull","note"])
    for t,v in tops.items():
        note={"VXUS":"matches 13.79% on StockAnalysis (via web search); includes 1.64% 'Slcmt1142' non-equity line",
              "VEA":"includes 1.11% 'Slbbh1142' non-equity line","VWO":"includes cash-like lines (2.93% Slcmt1142, 0.91% Mktliq)",
              "INDA":"includes 2.51% BlackRock cash fund","EWT":"includes cash lines (2.55%+2.44%)",
              "SPEM":"","EWJ":"","DXJ":"holdings call returned USD cash/forward lines >100%, excluded"}.get(t,"")
        w.writerow([t,round(sum(v),2),note])

# Generic illustration: new international buying needed to reach a target weight
# with no sales and equal returns, for a portfolio that starts at START_PCT international.
START_PCT = 5.0
with open(f"{out}/staging_math.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["target_intl_weight_pct","new_intl_money_needed_pct_of_today_portfolio"])  # start weight 5%
    for t in (10,15,20,25,30):
        w.writerow([t,round((t-START_PCT)/(1-t/100),1)])
print(open(f"{out}/selloff_nov2026.csv").read()); print(open(f"{out}/top10_concentration.csv").read()); print(open(f"{out}/staging_math.csv").read()); print(open(f"{out}/performance_to_2026-11-30.csv").read())
