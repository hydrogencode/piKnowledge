title: Shrink logs safely
keywords: logları temizle, journal küçült
1. sudo journalctl --vacuum-size=200M; set SystemMaxUse to cap it.
Pitfalls: deleting files open by services.
