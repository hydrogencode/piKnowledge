source: 9ea4beac6782
titel: Download-Geschwindigkeit begrenzen
keywords: hız sınırla, bandwidth limit, indirme hızı, trickle
1. curl --limit-rate 500k, wget --limit-rate, rsync --bwlimit.
2. Nützlich bei geteilten Verbindungen.
Fallstricke: Einheiten (k vs K).
