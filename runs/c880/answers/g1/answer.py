"""Answers Q2, Q3, Q10, Q16, Q17, Q32, Q4 from:
route 1 daily: EIA's own US48 daily demand (eia930_daily_demand, eia930:US48, demand_mwh, EIA's Eastern day);
route 2 daily: the sum of every balancing authority's hourly demand (eia930_ba_demand_hourly) over the Eastern day,
  only for days with every hour complete (prep.py, us48_daily_check.csv), and the sum of EIA's 13 regions in the daily table;
hourly: us48_hourly.csv from prep.py (route 1), checked by awk sums of the raw rows (route 2, awk_check.sh)."""
import pandas as pd, numpy as np
D = 'C:/Users/Shared/Documents/erw-w3/runs/c880/answers/g1/'
dd = pd.read_csv(D + 'us48_daily_raw.csv', header=None, names=['entity', 'variable', 'ts_utc', 'value', 'tz'])
dd['day'] = pd.to_datetime(dd['ts_utc'].str[:10])
d = dd.set_index('day')['value'].sort_index()
print('daily US48: first', d.index.min().date(), 'last', d.index.max().date(), 'rows', len(d))
allday = pd.date_range(d.index.min(), d.index.max(), freq='D')
print('missing days:', [str(x.date()) for x in allday.difference(d.index)])
print('lowest 5 daily values ever:'); print(d.nsmallest(5))
print('highest 3:'); print(d.nlargest(3))
chk = pd.read_csv(D + 'us48_daily_check.csv', index_col=0, parse_dates=True)
b = chk['mwh']
# Regions in the daily table
regs = ['CAL', 'CAR', 'CENT', 'FLA', 'MIDA', 'MIDW', 'NE', 'NW', 'NY', 'SE', 'SW', 'TEN', 'TEX']
src = 'C:/Users/Shared/Documents/erw/warehouse/output/eia930_daily_demand.csv'
nh = 0
with open(src, encoding='utf-8') as f:
    for line in f:
        if line.startswith('#'):
            nh += 1
        else:
            break
r = pd.read_csv(src, skiprows=nh, usecols=['entity', 'variable', 'ts_utc', 'value'])
r = r[r['entity'].isin(['eia930:' + x for x in regs]) & (r['variable'] == 'demand_mwh')]
r['day'] = pd.to_datetime(r['ts_utc'].str[:10])
rp = r.pivot_table(index='day', columns='entity', values='value', aggfunc='first')
rsum = rp.sum(axis=1, min_count=13)
rd = (rsum / d - 1) * 100
print('region-sum vs US48 daily: days', rd.notna().sum(), 'median diff %', rd.median(), 'days |diff|>0.5%', (rd.abs() > 0.5).sum())


def fmt(x):
    return 'n/a' if pd.isna(x) else f'{x/1e6:.3f}'


print('\n==== Q2 Christmas vs December weekdays (1-20) and December Sundays before Christmas, million MWh')
for y in range(2019, 2026):
    xmas = pd.Timestamp(y, 12, 25)
    days = pd.date_range(pd.Timestamp(y, 12, 1), pd.Timestamp(y, 12, 20))
    wk = [x for x in days if x.weekday() < 5]
    sun = [x for x in pd.date_range(pd.Timestamp(y, 12, 1), pd.Timestamp(y, 12, 24)) if x.weekday() == 6]
    for name, ser in (('EIA US48 daily', d), ('BA-hour sum', b), ('13-region sum', rsum)):
        c = ser.get(xmas, np.nan)
        wv = ser.reindex(wk)
        sv = ser.reindex(sun)
        a = wv.mean() if wv.notna().all() else np.nan
        s = sv.mean() if sv.notna().all() else np.nan
        print(f'{y} {name:15s} xmas {fmt(c)} ({xmas.day_name()}) weekdays n={len(wk)} {fmt(a)} pct {(c/a-1)*100:+.1f}  sundays {[str(x.date())[5:] for x in sun]} {fmt(s)} pct {(c/s-1)*100:+.1f}')

print('\n==== Q3 lowest day of each full year; rank of Dec 25 and Jan 1 (1 = lowest)')
for y in range(2019, 2026):
    for name, ser in (('EIA US48 daily', d), ('BA-hour sum', b)):
        yy = ser[(ser.index.year == y)]
        rk = yy.rank(method='min')
        lo = yy.idxmin()
        x = pd.Timestamp(y, 12, 25); n = pd.Timestamp(y, 1, 1)
        print(f'{y} {name:15s} days {len(yy)} lowest {lo.date()} {lo.day_name()} {fmt(yy.min())}  2nd {yy.nsmallest(2).index[1].date()} {fmt(yy.nsmallest(2).iloc[1])}  xmas rank {rk.get(x, np.nan)} {fmt(yy.get(x, np.nan))}  jan1 rank {rk.get(n, np.nan)} {fmt(yy.get(n, np.nan))}')
    yy = d[d.index.year == y]
    print('   five lowest (EIA):', [(str(i.date()), i.day_name()[:3], round(v / 1e6, 3)) for i, v in yy.nsmallest(5).items()])

print('\n==== Q10 New Year Day vs the Christmas just before it, and same calendar year')
for y in range(2019, 2027):
    n = pd.Timestamp(y, 1, 1); xp = pd.Timestamp(y - 1, 12, 25); xs = pd.Timestamp(y, 12, 25)
    for name, ser in (('EIA US48 daily', d), ('BA-hour sum', b)):
        print(f'{y} {name:15s} jan1 {fmt(ser.get(n, np.nan))} ({n.day_name()[:3]})  xmas before {fmt(ser.get(xp, np.nan))} ({xp.day_name()[:3]})  diff {(ser.get(n, np.nan)/ser.get(xp, np.nan)-1)*100:+.1f}%  xmas same year {fmt(ser.get(xs, np.nan))}')

print('\n==== Q17 1 Jan to newest whole day, 2026 vs 2025')
last = d.index.max()
print('newest day', last.date())
for name, ser in (('EIA US48 daily', d), ('13-region sum', rsum)):
    tot = {}
    for y in (2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026):
        span = pd.date_range(pd.Timestamp(y, 1, 1), pd.Timestamp(y, last.month, last.day))
        v = ser.reindex(span)
        tot[y] = v.sum() if v.notna().all() else np.nan
        print(f'  {name} {y}: days {len(span)} held {v.notna().sum()} total {tot[y]/1e6:.3f} million MWh')
    print(f'  {name} 2026 minus 2025: {(tot[2026]-tot[2025])/1e6:.3f} million MWh, {(tot[2026]/tot[2025]-1)*100:+.2f}%')
# without Feb 29 issues: 2024 leap; 2025 and 2026 not leap.

h = pd.read_csv(D + 'us48_hourly.csv', parse_dates=['ts_utc'])
h['ts_et'] = h['ts_utc'].dt.tz_convert('America/New_York')
h['year_et'] = h['ts_et'].dt.year
print('\n==== Q16 highest complete hour each year (Eastern year), MW')
print('hourly first', h['ts_utc'].min(), 'last', h['ts_utc'].max(), 'newest complete', h.loc[h['mw'].notna(), 'ts_utc'].max())
# also the sum of whatever BAs are present (incomplete hours), to see if a missing hour could hide a higher peak
for y, g in h.groupby('year_et'):
    gg = g[g['mw'].notna()]
    i = gg['mw'].idxmax()
    top3 = gg.nlargest(3, 'mw')
    inc = g[~g['complete']]
    print(f'{y} complete hours {len(gg)} of {len(g)}  peak {gg.loc[i, "mw"]:.0f} MW at {gg.loc[i, "ts_et"]} ET (UTC {gg.loc[i, "ts_utc"]})  incomplete hours in Jun-Sep: {int(((inc["ts_et"].dt.month>=6)&(inc["ts_et"].dt.month<=9)).sum())}')
    print('     top3:', [(str(t)[:16], round(v)) for t, v in zip(top3['ts_et'], top3['mw'])])
hh = h.set_index('ts_utc')
print('\n==== Q32 first week of December (1-7), 5 pm to 8 pm Eastern (hours starting 17, 18, 19), mean MW')
q32 = {}
for y in range(2018, 2027):
    g = h[(h['ts_et'].dt.year == y) & (h['ts_et'].dt.month == 12) & (h['ts_et'].dt.day <= 7) & (h['ts_et'].dt.hour.isin([17, 18, 19]))]
    q32[y] = g
    print(f'{y} hours {len(g)} held {g["mw"].notna().sum()} mean {g["mw"].mean():.0f} MW  max {g["mw"].max():.0f}  sum {g["mw"].sum():.0f}')
    with open(D + f'q32_hours_{y}.txt', 'w') as f:
        for t in g['ts_utc']:
            f.write(t.strftime('%Y-%m-%dT%H:%M:%SZ') + '\n')

print('\n==== Q4 New Year Eve night vs the same weekday night two weeks before and one week before, Eastern hours 20:00 to 03:00')
for y in range(2018, 2026):
    out = []
    for lab, start in (('NYE', pd.Timestamp(y, 12, 31, 20)), ('-7d', pd.Timestamp(y, 12, 24, 20)), ('-14d', pd.Timestamp(y, 12, 17, 20))):
        st = start.tz_localize('America/New_York')
        rng = pd.date_range(st, periods=8, freq='h')
        v = hh['mw'].reindex(rng.tz_convert('UTC'))
        out.append((lab, list(np.round(v.values / 1000, 1))))
        if lab == 'NYE':
            with open(D + f'q4_hours_{y}.txt', 'w') as f:
                for t in rng.tz_convert('UTC'):
                    f.write(t.strftime('%Y-%m-%dT%H:%M:%SZ') + '\n')
    print(y, 'hours start 20,21,22,23,00,01,02,03 ET, GW')
    for lab, vals in out:
        steps = np.round(np.diff(vals), 1)
        print('   ', lab, vals, ' change into each hour', list(steps))
