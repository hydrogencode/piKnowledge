title: Find what uses a port
keywords: port kullanımda, address already in use, port meşgul
1. ss -tlnp | grep :PORT shows the program; stop it or pick another port.
2. Check if it is your own old instance first.
Pitfalls: killing an unrelated system service.
