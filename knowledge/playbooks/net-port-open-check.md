title: Check if a port is open
keywords: port açık mı, servis dinliyor mu
1. ss -tlnp locally; nc -zv host port from another machine.
Pitfalls: testing from the same machine only.
