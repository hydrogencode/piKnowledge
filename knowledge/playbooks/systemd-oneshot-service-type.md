title: Use Type=oneshot for commands that run once and exit
keywords: systemd oneshot kullanimi, tek seferlik komut, servis tipi secimi
1. Set Type=oneshot in the [Service] section for a unit whose command is meant to run once and finish.
2. Combine with RemainAfterExit=yes if other units should treat it as active even after it exits.
3. Trigger it with a timer unit if it needs to run on a schedule rather than continuously.
4. Avoid Type=oneshot for anything meant to stay running in the background long-term.
Pitfalls: using the default service type for a command that exits immediately makes systemd treat the exit as an unexpected failure.
