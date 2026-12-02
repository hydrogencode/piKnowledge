source: 95333d3f3a83
title: Wi-Fi-, Netzwerk- und Internetprobleme
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. Status prüfen: nmcli device status, ip -br addr, und ping -c1 an eine bekannte öffentliche Adresse, dann an einen Namen (um DNS von der Konnektivität zu trennen).
2. Wi-Fi beitreten: nmcli device wifi list, dann nmcli device wifi connect "SSID" password "PASSWORD" (der Benutzer gibt das Passwort ein).
3. Wi-Fi einschalten, falls es blockiert ist: rfkill unblock wifi; das Land mit raspi-config nonint do_wifi_country TR festlegen.
4. DNS-Probleme: resolvectl status oder cat /etc/resolv.conf; mit dig oder nslookup testen.
5. Ändern Sie niemals die Verbindung, die der Agent selbst verwendet, ohne einen Fallback; bevorzugen Sie das Hinzufügen eines neuen Verbindungsprofils.
Fallen: Falsches Wi-Fi-Land deaktiviert einige Kanäle; 5 GHz-Netzwerke sind auf alten Adaptern nicht sichtbar; ein Captive Portal (Hotel, Schule), das einen Browser-Login durch den Benutzer erfordert.
