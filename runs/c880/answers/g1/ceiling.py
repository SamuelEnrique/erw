"""Q16: could an hour left out as incomplete (a balancing authority missing) hide a higher peak?
Ceiling = sum of the BAs present + each missing BA's own highest value in the whole table (after rules 1 and 1b
are not applied: a generous ceiling). Lists incomplete hours whose ceiling passes 745,000 MW."""
import pandas as pd
D = 'C:/Users/Shared/Documents/erw-w3/runs/c880/answers/g1/'
ba = pd.read_csv(D + 'ba_demand.csv')
ba['ts'] = pd.to_datetime(ba['ts_utc'], utc=True)
w = ba.pivot_table(index='ts', columns='entity', values='value', aggfunc='first')
h = pd.read_csv(D + 'us48_hourly.csv', parse_dates=['ts_utc']).set_index('ts_utc')
w = w.reindex(h.index)
active = w.notna().astype('int8').rolling(337, center=True, min_periods=1).max().astype(bool)
missing = active & w.isna()
p995 = w.quantile(0.999)
pres = w.sum(axis=1)
ceil = pres + missing.mul(p995, axis=1).sum(axis=1)
inc = ~h['complete']
c = ceil[inc]
print('incomplete hours', int(inc.sum()), 'with ceiling (present + missing BAs 99.9th pct) above 745,000:', int((c > 745000).sum()))
for t in c[c > 745000].index[:30]:
    print('  ', t, round(pres[t]), 'missing', [x for x in w.columns if missing.loc[t, x]], 'ceiling', round(c[t]))
