title: Wi-Fi, network and internet problems
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. Check the state: nmcli device status, ip -br addr, and ping -c1 to a known public address, then to a name (to separate DNS from connectivity).
2. Join Wi-Fi: nmcli device wifi list, then nmcli device wifi connect "SSID" password "PASSWORD" (the user gives the password).
3. Turn Wi-Fi on if it is blocked: rfkill unblock wifi; set the country with raspi-config nonint do_wifi_country TR.
4. DNS problems: resolvectl status or cat /etc/resolv.conf; test with dig or nslookup.
5. Never change the connection the agent itself uses without a fallback; prefer adding a new connection profile.
Pitfalls: wrong Wi-Fi country disables some channels; 5 GHz networks not visible on old adapters; a captive portal (hotel, school) that needs a browser login by the user.
