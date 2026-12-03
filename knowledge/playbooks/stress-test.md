title: Test stability under load
keywords: stres testi, yük testi pi, stabilite
1. stress-ng --cpu 4 --timeout 10m while watching temperature and throttling.
2. Check for undervoltage messages in dmesg.
Pitfalls: running on a weak supply.
