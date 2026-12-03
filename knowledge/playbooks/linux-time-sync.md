title: Fix clock and time sync
keywords: saat yanlış, ntp, zaman eşitle
1. timedatectl shows sync status; enable systemd-timesyncd or chrony.
2. No RTC on most Pis: time is wrong until network is up.
Pitfalls: certificates failing because the clock is wrong.
