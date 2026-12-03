title: Read and limit system logs
keywords: log, günlük, journalctl, syslog, hata kayıtları, error logs, log temizle, log size, disk dolu log
1. See errors of this boot: journalctl -b -p err --no-pager | tail -50.
2. Follow a service live: journalctl -u NAME -f; see the last lines: journalctl -u NAME -n 100 --no-pager.
3. Check log disk usage with journalctl --disk-usage; shrink with sudo journalctl --vacuum-size=200M.
4. Make the limit permanent with SystemMaxUse=200M in /etc/systemd/journald.conf, then restart systemd-journald.
5. Logs since a time: journalctl --since '1 hour ago'.
Pitfalls: deleting files under /var/log by hand while services write to them; logs on an SD card wearing it out.
