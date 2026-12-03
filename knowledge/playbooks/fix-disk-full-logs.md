title: Logs filled the disk
keywords: log diski doldurdu, var log dolu
1. journalctl --vacuum-size; find large files under var log; fix the app spamming logs.
Pitfalls: deleting active log files without restart.
