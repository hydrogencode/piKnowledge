title: Check that websites and services are up
keywords: uptime, site çalışıyor mu, monitoring, servis izleme, health check, kesinti
1. A small script can curl each URL with a timeout and record status and response time.
2. Run it with a systemd timer every few minutes; send an alert (ntfy, Telegram bot, email) only on state changes.
3. Uptime Kuma (container) gives a ready web dashboard.
4. Keep a log so outages can be seen later.
Pitfalls: alert spam on every check; checking too often.
