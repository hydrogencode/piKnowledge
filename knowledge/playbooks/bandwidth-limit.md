title: Limit download speed
keywords: hız sınırla, bandwidth limit, indirme hızı, trickle
1. curl --limit-rate 500k, wget --limit-rate, rsync --bwlimit.
2. Useful on shared connections.
Pitfalls: units (k vs K).
