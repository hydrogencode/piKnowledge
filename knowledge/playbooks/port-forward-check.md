title: Check whether the Pi can be reached from the internet
keywords: port forwarding, port yönlendirme, dışarıdan erişim, cgnat, public ip, modem ayarı
1. Compare the router's WAN address with the public address seen by a 'what is my IP' service; if they differ, the line is behind CGNAT.
2. Forward the port in the router to the Pi's fixed local address.
3. Test from outside (phone on mobile data), not from inside the home network.
4. Prefer a VPN or tunnel over opening ports.
Pitfalls: testing from the same network; double NAT.
