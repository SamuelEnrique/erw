"""Build a Lower 48 hourly demand series by summing every balancing authority's hourly
demand (eia930_ba_demand_hourly, demand_mw, extracted to ba_demand.csv by awk), with
completeness and cleaning rules, and compare its Eastern-day totals with EIA's own US48
daily demand (eia930_daily_demand, eia930:US48 demand_mwh, extracted to us48_daily_raw.csv).
Writes us48_hourly.csv and us48_daily_check.csv in this folder."""
import pandas as pd, numpy as np, sys
D = 'C:/Users/Shared/Documents/erw-w3/runs/c880/answers/g1/'
ba = pd.read_csv(D + 'ba_demand.csv', dtype={'value': 'float64'})
ba['ts'] = pd.to_datetime(ba['ts_utc'], utc=True)
dup = ba.duplicated(['entity', 'ts']).sum()
print('rows', len(ba), 'duplicate entity-hours', dup)
w = ba.pivot_table(index='ts', columns='entity', values='value', aggfunc='first')
full = pd.date_range(w.index.min(), w.index.max(), freq='h', tz='UTC')
w = w.reindex(full)
print('hours', len(w), 'BAs', w.shape[1])
present_before = w.notna().sum().sum()
# Rule 1, per BA: a value below 0, or above 2x that BA's own 99th percentile, is removed.
p99 = w.quantile(0.99)
bad = (w < 0) | (w > 2 * p99)
print('rule 1 removed BA-hours:', int(bad.sum().sum()))
for c in w.columns:
    n = int(bad[c].sum())
    if n:
        print('   ', c, n, 'max removed', float(w.loc[bad[c], c].max()))
w = w.mask(bad)
# Rule 1b, per BA: a one-hour jump, more than 25% and more than 5,000 MW away from the median of the four
# hours around it (two each side), is removed (PJM printed 224,345 MW for one hour on 13 July 2020).
nbm = pd.concat([w.shift(2), w.shift(1), w.shift(-1), w.shift(-2)]).groupby(level=0).median()
dev = (w - nbm).abs()
bad2 = (dev > 0.25 * nbm.abs()) & (dev > 5000)
print('rule 1b removed BA-hours:', int(bad2.sum().sum()))
print(dev.where(bad2).stack().sort_values(ascending=False).to_string())
w = w.mask(bad2)
# Completeness: an hour is complete when every BA that has any value within 7 days either side has a value.
active = w.notna().astype('int8').rolling(337, center=True, min_periods=1).max().astype(bool)
missing = active & w.isna()
complete = ~missing.any(axis=1)
s = w.sum(axis=1, min_count=1)
out = pd.DataFrame({'mw': s, 'complete': complete, 'n_ba': w.notna().sum(axis=1), 'n_missing': missing.sum(axis=1)})
out.loc[~out['complete'], 'mw'] = np.nan
print('complete hours', int(out['complete'].sum()), 'of', len(out))
# Rule 2, Lower 48: an hour more than 25% away from the median of the four hours around it is removed.
m = out['mw']
nb = pd.concat([m.shift(2), m.shift(1), m.shift(-1), m.shift(-2)], axis=1).median(axis=1)
r2 = (m.notna()) & (nb.notna()) & ((m - nb).abs() > 0.25 * nb)
print('rule 2 removed Lower 48 hours:', int(r2.sum()))
print(out.loc[r2].head(20))
out.loc[r2, 'mw'] = np.nan
out['ts_et'] = out.index.tz_convert('America/New_York')
out.index.name = 'ts_utc'
out.to_csv(D + 'us48_hourly.csv')
# Eastern-day totals where every hour of the day is held.
et = out.copy()
et['day'] = et['ts_et'].dt.strftime('%Y-%m-%d')
g = et.groupby('day').agg(mwh=('mw', 'sum'), held=('mw', 'count'), hours=('mw', 'size'))
g = g[g['held'] == g['hours']]
dd = pd.read_csv(D + 'us48_daily_raw.csv', header=None, names=['entity', 'variable', 'ts_utc', 'value', 'tz'])
dd['day'] = dd['ts_utc'].str[:10]
dd = dd.set_index('day')['value']
j = g.join(dd.rename('eia_daily'), how='inner')
j['diff_pct'] = (j['mwh'] / j['eia_daily'] - 1) * 100
print('days compared', len(j))
print(j['diff_pct'].describe())
print('days with |diff| > 1%:', int((j['diff_pct'].abs() > 1).sum()))
print(j[j['diff_pct'].abs() > 1].head(30))
j.to_csv(D + 'us48_daily_check.csv')
