source: 95333d3f3a83
titre : Problèmes de Wi-Fi, de réseau et d'internet
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. Vérifiez l'état : nmcli device status, ip -br addr, et ping -c1 vers une adresse publique connue, puis vers un nom (pour séparer le DNS de la connectivité).
2. Rejoignez le Wi-Fi : nmcli device wifi list, puis nmcli device wifi connect "SSID" password "PASSWORD" (l'utilisateur fournit le mot de passe).
3. Activez le Wi-Fi s'il est bloqué : rfkill unblock wifi ; définissez le pays avec raspi-config nonint do_wifi_country TR.
4. Problèmes DNS : resolvectl status ou cat /etc/resolv.conf ; testez avec dig ou nslookup.
5. Ne modifiez jamais la connexion utilisée par l'agent lui-même sans solution de repli ; préférez l'ajout d'un nouveau profil de connexion.
Pièges : un mauvais pays Wi-Fi désactive certains canaux ; les réseaux 5 GHz ne sont pas visibles sur les anciens adaptateurs ; un portail captif (hôtel, école) qui nécessite une connexion via navigateur par l'utilisateur.
