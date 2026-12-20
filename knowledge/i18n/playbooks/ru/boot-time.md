source: a4d86cf44c29
title: Узнайте, почему загрузка происходит медленно
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. Общее время: systemd-analyze; самые медленные модули: systemd-analyze blame | head -20.
2. Цепочка ожиданий: systemd-analyze critical-chain.
3. Распространенные причины: ожидание сети (NetworkManager-wait-online), неудачные монтирования, медленные SD-карты.
4. Отключите ненужные пользователю службы с помощью sudo systemctl disable NAME, предварительно проверив их назначение.
Ловушки: отключение служб, необходимых рабочему столу или агенту.
