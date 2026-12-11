#!/bin/sh
# Route 2 for build_bill.py: the average US household bill a month, October to September, 2016 to 2026, by awk on the raw rows.
# usage: sh bill_awk.sh <eia_retail_electricity_prices.csv> <eia_retail_sales_monthly.csv> > out.txt
grep -h -E '^eia:(retail_price|retail_sales|customers):US:RES,' "$1" "$2" | awk -F, '
{ m = substr($3, 1, 7); v[$2, m] = $4 }
END {
  for (y = 2016; y <= 2026; y++) {
    s = 0
    for (k = 0; k < 12; k++) {
      mo = (k < 3) ? k + 10 : k - 2; yr = (k < 3) ? y - 1 : y
      m = sprintf("%d-%02d", yr, mo)
      if (v["customers", m] == 0) { print "missing " m > "/dev/stderr"; exit 1 }
      s += v["retail_price", m] * v["retail_sales", m] / v["customers", m]
    }
    printf "%d %.4f\n", y, s / 12
  }
}'
