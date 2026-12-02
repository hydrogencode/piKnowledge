source: 95333d3f3a83
title: Wi-Fi, ağ ve internet sorunları
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. Durumu kontrol edin: nmcli device status, ip -br addr ve bilinen bir genel adrese, ardından bir isme (DNS ile bağlantıyı ayırmak için) ping -c1 atın.
2. Wi-Fi'ye katılın: nmcli device wifi list, ardından nmcli device wifi connect "SSID" password "PASSWORD" (şifreyi kullanıcı verir).
3. Engellenmişse Wi-Fi'yi açın: rfkill unblock wifi; raspi-config nonint do_wifi_country TR ile ülkeyi ayarlayın.
4. DNS sorunları: resolvectl status veya cat /etc/resolv.conf; dig veya nslookup ile test edin.
5. Ajanın kendisinin kullandığı bağlantıyı asla bir yedek olmadan değiştirmeyin; yeni bir bağlantı profili eklemeyi tercih edin.
Tuzaklar: yanlış Wi-Fi ülkesi bazı kanalları devre dışı bırakır; 5 GHz ağları eski adaptörlerde görünmez; kullanıcının tarayıcı girişi yapmasını gerektiren bir esir portal (otel, okul).
