title: Check disk health
keywords: disk sağlığı, smart, ssd ömrü
1. smartctl -a /dev/sda (smartmontools); some USB adapters need -d sat.
2. Watch reallocated sectors and wear level.
Pitfalls: adapters hiding SMART data.
