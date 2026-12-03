title: Rotate log files
keywords: log döndür, logrotate, log büyüyor
1. Add a config in the logrotate.d folder with daily, rotate 7, compress, missingok.
Pitfalls: app keeping old file open (use copytruncate or reload).
