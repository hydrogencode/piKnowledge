title: Restart services without breaking users
keywords: yeniden başlat servis, zero downtime, graceful restart
1. systemctl reload when the program supports it; otherwise restart at a quiet time.
2. Tell users before long interruptions.
Pitfalls: restarting during active work.
