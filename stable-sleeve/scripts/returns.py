import csv
def load(p):
    return {r['ticker']:r for r in csv.DictReader(open(p))}
n=load('data/closes_nov2026.csv'); y=load('data/closes_2022.csv')
out=[]
for t in n:
    a=n[t]; b=y.get(t)
    f=lambda x,z:(float(x)/float(z)-1)*100
    out.append(dict(ticker=t,
      selloff_nov12_to_nov20=round(f(a['close_2026-11-20'],a['close_2026-11-12']),2),
      selloff_nov13_to_nov20=round(f(a['close_2026-11-20'],a['close_2026-11-13']),2),
      squeeze_nov20_to_nov23=round(f(a['close_2026-11-23'],a['close_2026-11-20']),2),
      nov20_to_nov30=round(f(a['close_2026-11-30'],a['close_2026-11-20']),2),
      ret_2022_calendar=(round(f(b['dec2022'],b['dec2021']),2) if b else ''),
      maxdd_2022_monthend=(round(min(f(b[k],b['dec2021']) for k in ('jun2022','sep2022','dec2022')),2) if b else '')))
w=csv.DictWriter(open('data/behavior.csv','w',newline=''),fieldnames=out[0].keys())
w.writeheader(); w.writerows(out)
for r in out: print(r)
