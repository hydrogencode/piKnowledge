title: A service keeps restarting
keywords: servis çöküyor, service restart loop, failed service, servis hatası, systemctl failed
1. See why: systemctl status NAME and journalctl -u NAME -n 50 --no-pager.
2. Run the ExecStart command by hand as the service's user to see the error directly.
3. Common causes: wrong path, missing environment, permission, port in use.
4. After fixing: daemon-reload if the unit changed, then restart.
Pitfalls: start limit hit; reset with systemctl reset-failed.
