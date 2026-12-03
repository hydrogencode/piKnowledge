title: Keep a server's address stable with a DHCP reservation
keywords: router static ip reservation, sabit local adres, dhcp rezervasyon ayari
1. Find the device's MAC address from the router's connected devices list.
2. Create a DHCP reservation tying that MAC address to a specific IP address.
3. Reconnect or reboot the device so it picks up the reserved address.
4. Confirm the address stays the same across subsequent reboots.
Pitfalls: setting a static IP directly on the device without also reserving it on the router risks an address conflict if the router assigns that same address to another device.
