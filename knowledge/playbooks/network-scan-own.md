title: See devices on your own network
keywords: ağdaki cihazlar, network devices, ip bul, find devices, arp, nmap kendi ağım
1. List recently seen neighbours: ip neigh.
2. The router's device list is the most reliable source.
3. nmap -sn SUBNET pings the local subnet; only scan networks the user owns or may scan.
4. Match devices by MAC vendor or hostname.
Pitfalls: scanning networks you do not own.
