title: Wired network not working
keywords: ethernet çalışmıyor, kablo internet yok, lan sorunu, eth0
1. Check the link lights and ip -br link (eth0 UP).
2. Try another cable and router port.
3. Check that NetworkManager manages eth0 and gets an address (nmcli device status).
Pitfalls: static settings left over.
