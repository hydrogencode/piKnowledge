title: Cannot bind to port 80 or 443
keywords: port 80 izin, düşük port, bind hatası
1. Ports below 1024 need privileges; run behind nginx or give the binary cap_net_bind_service.
Pitfalls: running the app as root.
