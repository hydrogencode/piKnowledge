title: Read web server logs
keywords: nginx log, erişim kaydı, access log
1. Logs are in the nginx log folder under var; tail -f access.log shows live requests.
2. goaccess makes a readable report.
Pitfalls: logs filling the disk without rotation.
