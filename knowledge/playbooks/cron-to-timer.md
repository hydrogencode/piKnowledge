title: Run a command every N minutes with systemd timers
keywords: her 5 dakikada, every minute, periyodik, periodic, timer, zamanlayıcı, scheduled command, düzenli çalıştır
1. Create /etc/systemd/system/NAME.service with Type=oneshot and the full ExecStart command.
2. Create /etc/systemd/system/NAME.timer with OnBootSec=2min and OnUnitActiveSec=5min, plus [Install] WantedBy=timers.target.
3. Enable: sudo systemctl daemon-reload && sudo systemctl enable --now NAME.timer.
4. Check: systemctl list-timers and journalctl -u NAME.service.
5. Run once by hand for testing: sudo systemctl start NAME.service.
Pitfalls: relative paths and missing environment in the service; forgetting to enable the timer (not the service).
