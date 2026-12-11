"""Further checks for Q2 (2025, same days both routes), Q16 (incomplete hours), Q17 (span with three filled days; Jan-Sep;
retail sales) and Q32 (which 2025 hours are missing)."""
import pandas as pd, numpy as np
D = 'C:/Users/Shared/Documents/erw-w3/runs/c880/answers/g1/'
dd = pd.read_csv(D + 'us48_daily_raw.csv', header=None, names=['e', 'v', 'ts', 'value', 'tz'])
dd['day'] = pd.to_datetime(dd['ts'].str[:10])
d = dd.set_index('day')['value'].sort_index()
chk = pd.read_csv(D + 'us48_daily_check.csv', index_col=0, parse_dates=True)
b = chk['mwh']
print('== Q2 2025 on days both routes hold')
wk = [x for x in pd.date_range('2025-12-01', '2025-12-20') if x.weekday() < 5]
sun = [x for x in pd.date_range('2025-12-01', '2025-12-24') if x.weekday() == 6]
wk2 = [x for x in wk if x in b.index]; sun2 = [x for x in sun if x in b.index]
print('weekdays held by BA route', [str(x.date())[8:] for x in wk2], 'sundays', [str(x.date())[8:] for x in sun2])
x = pd.Timestamp('2025-12-25')
for name, s in (('EIA daily', d), ('BA sum', b)):
    a = s.reindex(wk2).mean(); su = s.reindex(sun2).mean()
    print(f'  {name}: xmas {s[x]:.0f} weekdays-held mean {a:.0f} ({(s[x]/a-1)*100:+.1f}%) sundays-held mean {su:.0f} ({(s[x]/su-1)*100:+.1f}%)')
print('  EIA daily, each December 2025 Sunday:', {str(k.date()): v for k, v in d.reindex(sun).items()})
print('  EIA daily, Saturdays of December 2025 before Christmas:', {str(k.date()): v for k, v in d.reindex([y for y in pd.date_range('2025-12-01', '2025-12-24') if y.weekday() == 5]).items()})

print('== Q16 incomplete hours: sum of the BAs present (a floor), largest per year, Jun-Sep')
h = pd.read_csv(D + 'us48_hourly.csv', parse_dates=['ts_utc'])
ba = pd.read_csv(D + 'ba_demand.csv')
ba['ts'] = pd.to_datetime(ba['ts_utc'], utc=True)
pres = ba.groupby('ts')['value'].sum()
h = h.set_index('ts_utc')
h['present_sum'] = pres.reindex(h.index)
h['ts_et'] = pd.to_datetime(h['ts_et'].str[:19])
inc = h[~h['complete']]
for y in range(2018, 2027):
    g = inc[inc['ts_et'].dt.year == y]
    if len(g):
        i = g['present_sum'].idxmax()
        print(f'  {y}: incomplete hours {len(g)}; largest present-sum {g.loc[i, "present_sum"]:.0f} at {i} missing {g.loc[i, "n_missing"]} BA(s)')
# which BAs missing in the top 2026 incomplete hours
w = ba.pivot_table(index='ts', columns='entity', values='value', aggfunc='first')
g = inc[(inc['ts_et'].dt.year == 2026)].nlargest(5, 'present_sum')
for t in g.index:
    row = w.loc[t] if t in w.index else None
    lst = w.loc[t - pd.Timedelta(days=1)]
    miss = [c for c in w.columns if pd.isna(row[c]) and not pd.isna(lst[c])]
    print('   ', t, round(g.loc[t, 'present_sum']), 'missing vs same hour a day before:', miss, [lst[c] for c in miss])
g = inc[(inc['ts_et'].dt.year == 2025)].nlargest(3, 'present_sum')
for t in g.index:
    row = w.loc[t]; lst = w.loc[t - pd.Timedelta(days=1)]
    miss = [c for c in w.columns if pd.isna(row[c]) and not pd.isna(lst[c])]
    print('   2025', t, round(g.loc[t, 'present_sum']), 'missing:', miss, [lst[c] for c in miss])

print('== Q17')
src = 'C:/Users/Shared/Documents/erw/warehouse/output/eia930_all_demand.csv'
nh = sum(1 for _ in open(src, encoding='utf-8') if _.startswith('#'))
a = pd.read_csv(src, skiprows=nh, usecols=['entity', 'variable', 'ts_utc', 'value'])
a = a[(a['entity'] == 'eia930:US48') & (a['variable'] == 'demand_mw')].copy()
a['ts'] = pd.to_datetime(a['ts_utc'], utc=True).dt.tz_convert('America/New_York')
ag = a.groupby(a['ts'].dt.strftime('%Y-%m-%d'))['value'].agg(['sum', 'count'])
fill = {}
for day in ('2026-10-30', '2026-11-05', '2026-11-06'):
    fill[pd.Timestamp(day)] = ag.loc[day, 'sum']
    print('  fill', day, ag.loc[day, 'sum'], 'hours', ag.loc[day, 'count'])
# how well the all_demand day sums match the daily table on days both hold
both = pd.Series({pd.Timestamp(k): v for k, v in ag['sum'].items() if ag.loc[k, 'count'] == 24}).reindex(d.index).dropna()
diff = (both / d.reindex(both.index) - 1) * 100
print('  all_demand Eastern-day sums vs daily table: days', len(diff), 'median', round(diff.median(), 3), 'max abs', round(diff.abs().max(), 3))
d2 = pd.concat([d, pd.Series(fill)]).sort_index()
tot = {}
for y in range(2019, 2027):
    span = pd.date_range(f'{y}-01-01', f'{y}-12-10')
    v = d2.reindex(span)
    tot[y] = v.sum() if v.notna().all() else np.nan
    js = d.reindex(pd.date_range(f'{y}-01-01', f'{y}-09-30'))
    print(f'  {y}: 1 Jan-10 Dec {tot[y]:.0f} MWh ({len(span)} days)   Jan-Sep (daily table only) {js.sum():.0f} held {js.notna().sum()}/{len(js)}')
print(f'  2026 vs 2025, 1 Jan-10 Dec: {tot[2026]-tot[2025]:.0f} MWh {(tot[2026]/tot[2025]-1)*100:+.2f}%')
j26 = d.reindex(pd.date_range('2026-01-01', '2026-09-30')).sum(); j25 = d.reindex(pd.date_range('2025-01-01', '2025-09-30')).sum()
print(f'  2026 vs 2025, Jan-Sep: {j26-j25:.0f} MWh {(j26/j25-1)*100:+.2f}%')
src = 'C:/Users/Shared/Documents/erw/warehouse/output/eia_retail_sales_monthly.csv'
nh = sum(1 for _ in open(src, encoding='utf-8') if _.startswith('#'))
rs = pd.read_csv(src, skiprows=nh, usecols=['entity', 'variable', 'ts_utc', 'value'])
us = rs[rs['entity'] == 'eia:retail_sales:US:ALL'].copy()
us['m'] = us['ts_utc'].str[:7]
us = us.set_index('m')['value']
r25 = us[[f'2025-{m:02d}' for m in range(1, 10)]].sum(); r26 = us[[f'2026-{m:02d}' for m in range(1, 10)]].sum()
print(f'  retail sales US all sectors Jan-Sep: 2025 {r25:.0f} 2026 {r26:.0f} MWh, {(r26/r25-1)*100:+.2f}%, diff {r26-r25:.0f}')
print('  2026 months held:', [k for k in us.index if k.startswith('2026')])

print('== Q32 2025 missing hours')
hrs = [pd.Timestamp(x.strip()) for x in open(D + 'q32_hours_2025.txt')]
print(h.reindex(hrs)[['ts_et', 'mw', 'n_missing', 'present_sum']])
