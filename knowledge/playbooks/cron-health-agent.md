title: Check that scheduled jobs ran
keywords: zamanlanmış iş kontrol, timer çalıştı mı, job monitor
1. systemctl list-timers shows last and next runs; journalctl -u NAME shows results.
2. Send an alert when a job fails (OnFailure=).
Pitfalls: silent failures.
