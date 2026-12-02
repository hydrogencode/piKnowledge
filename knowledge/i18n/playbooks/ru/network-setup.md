source: 95333d3f3a83
title: Проблемы с Wi-Fi, сетью и интернетом
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. Проверьте состояние: nmcli device status, ip -br addr и ping -c1 до известного публичного адреса, затем до имени (чтобы отделить DNS от подключения).
2. Подключитесь к Wi-Fi: nmcli device wifi list, затем nmcli device wifi connect "SSID" password "PASSWORD" (пароль вводит пользователь).
3. Включите Wi-Fi, если он заблокирован: rfkill unblock wifi; установите страну с помощью raspi-config nonint do_wifi_country TR.
4. Проблемы с DNS: resolvectl status или cat /etc/resolv.conf; протестируйте с помощью dig или nslookup.
5. Никогда не меняйте соединение, которое использует сам агент, без резервного варианта; предпочтительнее добавлять новый профиль соединения.
Ловушки: неправильная страна Wi-Fi отключает некоторые каналы; сети 5 ГГц не видны на старых адаптерах; captive portal (отель, школа), требующий входа через браузер пользователем.
