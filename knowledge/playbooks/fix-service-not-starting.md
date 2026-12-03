title: Service will not start
keywords: servis başlamıyor, systemd hata
1. systemctl status and journalctl -u for the error; run ExecStart manually as the service user.
Pitfalls: permissions on files.
