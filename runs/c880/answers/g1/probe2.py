"""Checks: the 2020-07-13 spike, which BAs are missing in the Q32 hours, daily completeness of the
three days the daily table lacks in 2026, and EIA's direct US48 hourly (eia930_all_demand) against the BA sum."""
import pandas as pd, numpy as np
D = 'C:/Users/Shared/Documents/erw-w3/runs/c880/answers/g1/'
ba = pd.read_csv(D + 'ba_demand.csv')
ba['ts'] = pd.to_datetime(ba['ts_utc'], utc=True)
w = ba.pivot_table(index='ts', columns='entity', values='value', aggfunc='first')
# 1. spike
t = pd.Timestamp('2020-07-13T22:00:00Z')
rng = pd.date_range(t - pd.Timedelta(hours=3), t + pd.Timedelta(hours=3), freq='h')
sub = w.reindex(rng)
d1 = (sub.loc[t] - sub.drop(index=t).median())
print('2020-07-13 22Z: BAs furthest above their neighbouring hours median:')
print(d1.sort_values(ascending=False).head(5))
print(sub[d1.sort_values(ascending=False).index[:2]])
# all large single-hour jumps over 10 GW in any BA relative to the median of 4 neighbours
nb = pd.concat([w.shift(2), w.shift(1), w.shift(-1), w.shift(-2)]).groupby(level=0).median()
jump = (w - nb)
big = jump.stack()
big = big[big.abs() > 10000]
print('BA-hours more than 10 GW away from the median of the four hours around them:', len(big))
print(big.sort_values().head(10)); print(big.sort_values().tail(15))
# 2. missing BAs in Q32 hours
h = pd.read_csv(D + 'us48_hourly.csv', parse_dates=['ts_utc'])
h = h.set_index('ts_utc')
active = w.notna().astype('int8').rolling(337, center=True, min_periods=1).max().astype(bool)
for y in (2018, 2025, 2026):
    hrs = [pd.Timestamp(x.strip()) for x in open(D + f'q32_hours_{y}.txt')]
    hrs = [x.tz_localize('UTC') if x.tzinfo is None else x for x in hrs]
    miss = (active.reindex(hrs) & w.reindex(hrs).isna())
    print(y, 'missing BAs in Q32 hours:', {c: int(miss[c].sum()) for c in miss.columns if miss[c].sum()})
    pres = w.reindex(hrs).sum(axis=1)
    print('   sum of present BAs, mean MW', round(pres.mean()), 'n', len(pres))
    # BA sizes of the missing
    for c in [c for c in miss.columns if miss[c].sum()]:
        print('   ', c, 'typical MW in these hours (median of present)', w.reindex(hrs)[c].median(), 'median over Dec 1-14', w.loc[f'{y}-12-01':f'{y}-12-14', c].median())
# 3. EIA direct US48 hourly
src = 'C:/Users/Shared/Documents/erw/warehouse/output/eia930_all_demand.csv'
nh = sum(1 for _ in open(src, encoding='utf-8') if _.startswith('#'))
a = pd.read_csv(src, skiprows=nh, usecols=['entity', 'variable', 'ts_utc', 'value'])
a = a[(a['entity'] == 'eia930:US48') & (a['variable'] == 'demand_mw')].copy()
a['ts'] = pd.to_datetime(a['ts_utc'], utc=True)
a = a.set_index('ts')['value'].sort_index()
print('all_demand US48 hourly', a.index.min(), a.index.max(), len(a), 'min', a.min(), 'max', a.max())
j = pd.concat([a.rename('api'), h['mw'].rename('basum')], axis=1).dropna()
j['pct'] = (j['basum'] / j['api'] - 1) * 100
print('overlap hours', len(j), 'median pct diff', j['pct'].median(), 'abs>1%', (j['pct'].abs() > 1).sum())
hrs = [pd.Timestamp(x.strip()) for x in open(D + 'q32_hours_2026.txt')]
v = a.reindex(hrs)
print('2026 Q32 from all_demand: held', v.notna().sum(), 'mean', round(v.mean()), 'max', v.max())
print(pd.DataFrame({'api': v, 'basum': h['mw'].reindex(hrs)}))
# 4. three days missing in the daily table, 2026: BA-hour Eastern-day sums
chk = pd.read_csv(D + 'us48_daily_check.csv', index_col=0)
et = h.copy(); et['day'] = pd.to_datetime(et['ts_et'].str[:10])
g = et.groupby('day')['mw'].agg(['sum', 'count', 'size'])
print(g.loc[['2026-10-29', '2026-10-30', '2026-10-31', '2026-11-04', '2026-11-05', '2026-11-06', '2026-11-07']])
dd = pd.read_csv(D + 'us48_daily_raw.csv', header=None, names=['e', 'v', 'ts', 'value', 'tz'])
dd['day'] = dd['ts'].str[:10]
print(dd.set_index('day').loc[['2026-10-29', '2026-10-31', '2026-11-04', '2026-11-07'], 'value'])
# API daily sums for those days in Eastern time from all_demand
ae = a.copy(); ae.index = ae.index.tz_convert('America/New_York')
ag = ae.groupby(ae.index.strftime('%Y-%m-%d')).agg(['sum', 'count'])
print(ag.loc[['2026-10-29', '2026-10-30', '2026-10-31', '2026-11-04', '2026-11-05', '2026-11-06', '2026-11-07']])
