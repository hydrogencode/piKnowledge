source: 9ea4beac6782
title: Ограничение скорости загрузки
keywords: hız sınırla, bandwidth limit, indirme hızı, trickle
1. curl --limit-rate 500k, wget --limit-rate, rsync --bwlimit.
2. Полезно при использовании общих подключений.
Подводные камни: единицы измерения (k против K).
