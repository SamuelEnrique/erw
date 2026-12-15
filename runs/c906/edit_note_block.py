"""Chain 906, session 22114: the open note's large-load section reads the fixed block (neutral words only)."""
from pathlib import Path

p = Path("docs/methods/private_data.md")
s = p.read_text(encoding="utf-8")


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)


rep('''taken interval by interval |
| CO2 at the average rate | the energy times the grid's average rate of the hour the interval starts in, in tonnes |''',
    '''taken interval by interval |
| On a fixed block (since session 22114) | when the terms hold `contract_mw`, the newest value on or before the interval's start: the block's energy, `contract_mw` for the interval's length, at the contract's price, and the load's energy above the block bought, or below it sold, at the hub's price in the same interval. It is the same as the load bought at the hub plus the block times the contract's price less the hub's: a fixed volume settled against the hub |
| CO2 at the average rate | the energy times the grid's average rate of the hour the interval starts in, in tonnes |''')
rep('''| The tonnes at each rate, the load's energy-weighted rate and the plain mean of each, and the marginal tonnes less the average | the intervals with both rates |''',
    '''| On the block, its difference from the hub, each also per MWh of the load; the block's energy; the energy bought above it and sold below it; the count of intervals in which the load was below the block | the intervals with every hub price inside them and `contract_mw` and the contract's price in force at their start |
| The tonnes at each rate, the load's energy-weighted rate and the plain mean of each, and the marginal tonnes less the average | the intervals with both rates |''')
rep('''| `contract_mw` is not read, and the answer says so | the load's own intervals give its size |''',
    '''| `contract_mw` is read only as the block. Terms without it leave the block's figures empty, and the answer says so; the share's arithmetic needs no size | the load's own intervals give its energy (session 22114: until then `contract_mw` was not read) |''')
rep('''not a real contract (no shape, settlement point, collateral or term; a block of fixed megawatts is not modeled);''',
    '''not a real contract (no shape, settlement point, collateral or term); the block, a fixed volume with no shape by hour, no delivery point and no cap on the energy sold back;''')
rep('''The replication makes every interval's figures again (the hub's price, the terms in force, both rates), sums again,''',
    '''The replication makes every interval's figures again (the hub's price, the terms in force, the block, both rates), sums again,''')
assert chr(0x2014) not in s and chr(0x2013) not in s
p.write_text(s, encoding="utf-8", newline="\n")

h = Path("docs/private_data.md")
t = h.read_text(encoding="utf-8")
a = ("`large` takes a large load's own intervals (a meter file typed with `--kind meter --state TX`) and its contract (a "
     "terms file under the same label, with `contract_price` and `contract_share`). In each interval it sets the energy at "
     "ERCOT's hub price beside the same energy on the contract, by the terms in force at the interval's start.")
b = ("`large` takes a large load's own intervals (a meter file typed with `--kind meter --state TX`) and its contract (a "
     "terms file under the same label, with `contract_price` and `contract_share`, and `contract_mw` if the contract is "
     "a fixed block). In each interval it sets the energy at ERCOT's hub price beside the same energy on the contract, by "
     "the terms in force at the interval's start; with `contract_mw`, also the block at the contract's price and the "
     "energy above or below it at the hub's price.")
assert t.count(a) == 1
t = t.replace(a, b)
assert chr(0x2014) not in t and chr(0x2013) not in t
h.write_text(t, encoding="utf-8", newline="\n")
print("notes edited")
