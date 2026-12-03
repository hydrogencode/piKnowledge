title: Turn the Pi into a Wi-Fi hotspot
keywords: hotspot, access point, erişim noktası, wifi yayını, kablosuz ağ oluştur
1. With NetworkManager: nmcli device wifi hotspot ifname wlan0 ssid NAME password PASS (the user picks the password).
2. If the Pi uses Wi-Fi for its own internet, a hotspot on the same adapter cuts it; use Ethernet or a second USB Wi-Fi adapter.
3. Make it start at boot with connection autoconnect yes.
4. Clients get addresses from NetworkManager's shared mode.
Pitfalls: losing the agent's own connection when starting the hotspot.
