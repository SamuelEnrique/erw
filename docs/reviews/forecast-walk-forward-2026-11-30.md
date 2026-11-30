# The ERW forecast with each day's method chosen walk-forward: what moved (30 November 2026)

Session 11808 (chain 790), after landing 4 (`0afdb4a50`, row 209, chain 795's decision of 29 November on the forecast audit's finding 4). The four files of 28 November were kept aside and built again on the tables of 29 November; a day or two of new hours is in the second column too, so a move of the last digit is partly that. MAE in MW for demand and USD per MWh for prices.

## The places (`scores.json`), the last two years

189 series: the error is higher in 31, lower in 0, the same (to 0.05 percent) in 158.

| Place | Series | MAE before | MAE after | Change, percent | Hours before | Hours after |
|---|---|---|---|---|---|---|
| region-cent | demand_peak | 2,285.60 | 2,927.60 | +28.09 | 319 | 319 |
| ba-swpp | demand_peak | 2,479.10 | 2,780.80 | +12.17 | 702 | 702 |
| ba-fmpp | demand_peak | 199.00 | 222.00 | +11.56 | 691 | 691 |
| ba-walc | demand_peak | 105.00 | 114.90 | +9.43 | 687 | 687 |
| ba-psco | demand_peak | 492.40 | 529.80 | +7.60 | 721 | 721 |
| ba-spa | demand_peak | 5.40 | 5.70 | +5.56 | 96 | 96 |
| ba-psco | demand | 361.48 | 368.64 | +1.98 | 17,510 | 17,510 |
| ba-sceg | demand_peak | 318.40 | 323.90 | +1.73 | 657 | 657 |
| ba-ciso | price | 5.89 | 5.99 | +1.70 | 17,516 | 17,516 |
| ba-scl | demand_peak | 55.50 | 56.40 | +1.62 | 725 | 725 |
| region-cal | price | 5.91 | 6.00 | +1.52 | 17,468 | 17,468 |
| region-cent | price | 14.51 | 14.70 | +1.31 | 17,157 | 17,157 |
| ba-swpp | price | 14.53 | 14.70 | +1.17 | 17,157 | 17,157 |
| ba-tidc | demand_peak | 27.50 | 27.80 | +1.09 | 667 | 667 |
| ba-nwmt | demand_peak | 74.30 | 75.10 | +1.08 | 724 | 724 |
| ba-iid | demand_peak | 57.40 | 58.00 | +1.05 | 659 | 659 |
| ba-srp | demand_peak | 443.50 | 446.60 | +0.70 | 729 | 729 |
| ba-tepc | demand_peak | 133.00 | 133.80 | +0.60 | 729 | 729 |
| ba-sec | net_demand | 34.40 | 34.60 | +0.58 | 17,380 | 17,381 |
| ba-ciso | demand_peak | 1,541.70 | 1,549.80 | +0.53 | 722 | 722 |
| ba-epe | demand_peak | 107.70 | 108.20 | +0.46 | 728 | 728 |
| ba-pnm | demand_peak | 91.50 | 91.90 | +0.44 | 729 | 729 |
| ba-sec | demand | 33.19 | 33.33 | +0.42 | 17,210 | 17,210 |
| ba-sec | demand_peak | 57.80 | 58.00 | +0.35 | 669 | 669 |
| region-cal | demand_peak | 1,948.90 | 1,952.70 | +0.19 | 700 | 700 |

## The places (`scores.json`), the whole backtest

203 series: the error is higher in 169, lower in 12, the same (to 0.05 percent) in 22.

| Place | Series | MAE before | MAE after | Change, percent | Hours before | Hours after |
|---|---|---|---|---|---|---|
| ba-swpp | price | 34.59 | 23.58 | -31.83 | 48,313 | 48,313 |
| region-cent | price | 34.60 | 23.61 | -31.76 | 48,073 | 48,073 |
| ba-psco | demand_peak | 662.60 | 554.20 | -16.36 | 2,636 | 2,636 |
| ba-sec | net_demand | 45.90 | 51.10 | +11.33 | 54,499 | 63,115 |
| ba-spa | demand_peak | 10.40 | 9.50 | -8.65 | 1,564 | 1,564 |
| region-ten | demand_peak | 1,908.00 | 1,789.30 | -6.22 | 2,689 | 2,689 |
| ba-tva | demand_peak | 1,908.00 | 1,789.30 | -6.22 | 2,689 | 2,689 |
| region-cent | demand_peak | 2,148.70 | 2,232.10 | +3.88 | 2,203 | 2,203 |
| ba-fmpp | demand_peak | 207.90 | 215.40 | +3.61 | 2,638 | 2,638 |
| ba-swpp | demand_peak | 2,214.10 | 2,284.90 | +3.20 | 2,668 | 2,668 |
| ba-ciso | demand_peak | 1,487.00 | 1,530.60 | +2.93 | 2,683 | 2,683 |
| ba-nwmt | demand_peak | 74.00 | 76.00 | +2.70 | 2,658 | 2,658 |
| ba-tidc | demand | 18.10 | 18.53 | +2.38 | 62,865 | 62,865 |
| ba-scl | demand_peak | 55.40 | 56.70 | +2.35 | 2,668 | 2,668 |
| region-cal | demand | 1,316.20 | 1,346.88 | +2.33 | 63,346 | 63,346 |
| ba-miso | demand | 2,817.28 | 2,881.70 | +2.29 | 64,859 | 64,859 |
| ba-ciso | demand | 1,080.49 | 1,104.43 | +2.22 | 64,735 | 64,735 |
| ba-pge | demand | 120.84 | 123.48 | +2.18 | 64,978 | 64,978 |
| region-midw | demand | 3,228.83 | 3,297.51 | +2.13 | 64,582 | 64,582 |
| ba-scl | demand | 46.57 | 47.55 | +2.10 | 64,698 | 64,698 |
| ba-pacw | demand | 111.26 | 113.60 | +2.10 | 64,979 | 64,979 |
| ba-miso | demand_peak | 3,562.10 | 3,636.00 | +2.07 | 2,688 | 2,688 |
| region-nw | demand | 1,147.84 | 1,170.27 | +1.95 | 48,508 | 48,508 |
| ba-iid | net_demand | 47.00 | 47.90 | +1.91 | 62,825 | 63,041 |
| ba-psei | demand | 145.97 | 148.73 | +1.89 | 50,768 | 50,768 |

## The hubs (`price_hubs.json`), the last two years

4 series: the error is higher in 1, lower in 0, the same (to 0.05 percent) in 3.

| Place | Series | MAE before | MAE after | Change, percent | Hours before | Hours after |
|---|---|---|---|---|---|---|
| hub-caiso-np15 | price | 5.07 | 5.08 | +0.20 | 17,516 | 17,516 |

## The hubs (`price_hubs.json`), the whole backtest

4 series: the error is higher in 1, lower in 0, the same (to 0.05 percent) in 3.

| Place | Series | MAE before | MAE after | Change, percent | Hours before | Hours after |
|---|---|---|---|---|---|---|
| hub-caiso-np15 | price | 5.41 | 5.43 | +0.37 | 22,412 | 22,412 |

## Ten years of demand (`long_backtest.json`)

| Place | Method before | Method after | MAE of the whole span, before | After | Change, percent |
|---|---|---|---|---|---|
| region-cal | regression_recent | regression_recent | 1,293.45 | 1,319.77 | +2.03 |
| region-car | regression_recent | regression_recent | 1,789.19 | 1,797.91 | +0.49 |
| region-cent | regression_recent | regression_recent | 1,555.54 | 1,576.99 | +1.38 |
| region-fla | regression_recent | regression_recent | 1,779.88 | 1,784.49 | +0.26 |
| region-mida | regression_recent | regression_recent | 4,670.99 | 4,725.08 | +1.16 |
| region-midw | regression_recent | regression_recent | 3,251.75 | 3,333.72 | +2.52 |
| region-ne | regression_recent | regression_recent | 888.34 | 898.86 | +1.18 |
| region-nw | regression_recent | regression_recent | 1,115.34 | 1,135.22 | +1.78 |
| region-ny | regression_recent | regression_recent | 901.39 | 913.88 | +1.39 |
| region-se | regression_recent | regression_recent | 1,767.89 | 1,776.84 | +0.51 |
| region-sw | regression_recent | regression_recent | 612.09 | 615.79 | +0.60 |
| region-ten | regression_recent | regression_recent | 1,375.97 | 1,385.53 | +0.69 |
| region-tex | regression_recent | regression_recent | 2,731.87 | 2,739.71 | +0.29 |
| ba-bpat | regression_recent | regression_recent | 247.34 | 249.43 | +0.84 |
| ba-ciso | regression_recent | regression_recent | 1,063.11 | 1,084.92 | +2.05 |
| ba-cple | regression_recent | regression_recent | 658.00 | 659.96 | +0.30 |
| ba-duk | regression_recent | regression_recent | 869.65 | 874.73 | +0.58 |
| ba-erco | regression_recent | regression_recent | 2,731.87 | 2,739.71 | +0.29 |
| ba-fpc | regression_recent | regression_recent | 490.83 | 492.22 | +0.28 |
| ba-fpl | regression_recent | regression_recent | 980.79 | 984.35 | +0.36 |
| ba-isne | regression_recent | regression_recent | 888.34 | 898.86 | +1.18 |
| ba-miso | regression_recent | regression_recent | 2,847.51 | 2,925.13 | +2.73 |
| ba-nyis | regression_recent | regression_recent | 901.39 | 913.88 | +1.39 |
| ba-pace | regression_recent | regression_recent | 227.67 | 230.35 | +1.18 |
| ba-pjm | regression_recent | regression_recent | 4,699.99 | 4,760.30 | +1.28 |
| ba-psco | regression | regression | 322.13 | 333.52 | +3.54 |
| ba-soco | regression_recent | regression_recent | 1,699.66 | 1,704.09 | +0.26 |
| ba-swpp | regression_recent | regression_recent | 1,555.84 | 1,577.09 | +1.37 |
| ba-tva | regression_recent | regression_recent | 1,375.97 | 1,385.53 | +0.69 |
| ba-aeci | regression_recent | regression_recent | 254.71 | 255.73 | +0.40 |
| ba-ava | regression_recent | regression_recent | 65.51 | 65.96 | +0.69 |
| ba-azps | regression_recent | regression_recent | 224.31 | 225.53 | +0.54 |
| ba-banc | regression_recent | regression_recent | 122.84 | 123.92 | +0.88 |
| ba-chpd | regression_recent | regression_recent | 13.43 | 13.48 | +0.37 |
| ba-cplw | regression_recent | regression_recent | 46.72 | 47.01 | +0.62 |
| ba-dopd | regression_recent | regression_recent | 12.24 | 12.29 | +0.41 |
| ba-epe | regression_recent | regression_recent | 58.48 | 59.24 | +1.30 |
| ba-fmpp | regression_recent | regression_recent | 142.23 | 142.89 | +0.46 |
| ba-gcpd | regression_recent | regression_recent | 20.93 | 21.04 | +0.53 |
| ba-hst | regression_recent | regression_recent | 5.49 | 5.51 | +0.36 |
| ba-iid | regression_recent | regression_recent | 36.22 | 36.39 | +0.47 |
| ba-ipco | regression_recent | regression_recent | 101.30 | 102.08 | +0.77 |
| ba-jea | regression_recent | regression_recent | 120.97 | 121.52 | +0.45 |
| ba-ldwp | regression | regression | 192.36 | 192.48 | +0.06 |
| ba-lgee | regression_recent | regression_recent | 314.87 | 317.96 | +0.98 |
| ba-nevp | regression_recent | regression_recent | 209.12 | 210.20 | +0.52 |
| ba-nwmt | regression_recent | regression_recent | 56.54 | 57.04 | +0.88 |
| ba-pacw | regression_recent | regression_recent | 116.70 | 117.42 | +0.62 |
| ba-pge | regression_recent | regression_recent | 117.55 | 119.38 | +1.56 |
| ba-pnm | regression_recent | regression_recent | 63.86 | 64.41 | +0.86 |
| ba-psei | regression_recent | regression_recent | 149.64 | 152.12 | +1.66 |
| ba-sc | regression_recent | regression_recent | 220.93 | 221.72 | +0.36 |
| ba-sceg | regression_recent | regression_recent | 212.35 | 213.01 | +0.31 |
| ba-scl | regression_recent | regression_recent | 46.67 | 47.45 | +1.67 |
| ba-sec | regression_recent | regression_recent | 46.53 | 46.71 | +0.39 |
| ba-spa | regression | regression | 6.96 | 7.03 | +1.01 |
| ba-srp | regression_recent | regression_recent | 240.56 | 241.86 | +0.54 |
| ba-tal | regression_recent | regression_recent | 26.77 | 26.93 | +0.60 |
| ba-tec | regression_recent | regression_recent | 181.81 | 182.64 | +0.46 |
| ba-tepc | regression_recent | regression_recent | 126.40 | 126.83 | +0.34 |
| ba-tidc | regression_recent | regression_recent | 17.96 | 18.25 | +1.61 |
| ba-tpwr | regression_recent | regression_recent | 26.37 | 26.68 | +1.18 |
| ba-walc | regression_recent | regression_recent | 69.57 | 69.71 | +0.20 |

1 places the same in both (to 0.05 percent).

## The long price backtest (`long_price.json`)

| Place | Method before | Method after | MAE of the whole span, before | After | Change, percent |
|---|---|---|---|---|---|
| region-tex | yesterday | yesterday | 19.82 | 19.83 | +0.05 |
| ba-erco | yesterday | yesterday | 19.82 | 19.83 | +0.05 |
| region-cent | regression | regression | 29.75 | 21.00 | -29.41 |
| ba-swpp | regression | regression | 29.76 | 20.98 | -29.50 |
| region-cal | regression | regression | 6.31 | 6.33 | +0.32 |
| ba-ciso | regression | regression | 6.30 | 6.31 | +0.16 |
| hub-ercot-houston | yesterday | yesterday | 19.38 | 19.39 | +0.05 |
| hub-ercot-south | yesterday | yesterday | 19.27 | 19.29 | +0.10 |
| hub-ercot-west | yesterday | yesterday | 23.12 | 23.14 | +0.09 |
| hub-caiso-np15 | regression | regression | 5.41 | 5.43 | +0.37 |

0 places the same in both (to 0.05 percent).


## The replications after the rebuild

Scores 49,280 of 49,280 (the regression refitted 1,024 of 1,024); net demand 229 of 229; the day-ahead price and its hubs 3,936 of 3,936; the longer backtest 3,128 of 3,128 groups; the longer price backtest 105 of 105 groups.

## Read beside this

- The error is higher nearly everywhere because the method of each day is now chosen on the two years that end before it, not on the days it is scored on: the old figure was a little flattering, the new one is what a reader would have had.
- SPP and the Central region are the exception in the long price backtest (SPP 29.76 to 20.98 USD per MWh, the Central region 29.75 to 21.00). SPP by year: 2021 from 112.83 to 67.89, 2022 from 29.77 to 19.09, 2023 from 12.41 to 11.24, because the choice of those days is yesterday's price, and 2024 from 12.27 to 14.19, where it stayed there too long; 2019, 2020, 2025 and 2026 move by 0.04 or less.
- The method chosen for tomorrow is the same at every place in the long files.
