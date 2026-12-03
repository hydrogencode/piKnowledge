title: Harden systemd services
keywords: systemd güvenlik, protecthome, servis sıkılaştır
1. Add NoNewPrivileges, ProtectSystem=strict, PrivateTmp; test the service still works.
Pitfalls: breaking needed access.
