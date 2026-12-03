title: Service fails with exit code
keywords: status=1/failure, servis başlamıyor
1. journalctl -u NAME -n 50 shows the real error; check paths, user and working directory in the unit.
Pitfalls: guessing without reading the log.
