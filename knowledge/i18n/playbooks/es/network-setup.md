source: 95333d3f3a83
título: Problemas de Wi-Fi, red e internet
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. Compruebe el estado: nmcli device status, ip -br addr, y ping -c1 a una dirección pública conocida, luego a un nombre (para separar DNS de la conectividad).
2. Únase a Wi-Fi: nmcli device wifi list, luego nmcli device wifi connect "SSID" password "PASSWORD" (el usuario proporciona la contraseña).
3. Encienda el Wi-Fi si está bloqueado: rfkill unblock wifi; establezca el país con raspi-config nonint do_wifi_country TR.
4. Problemas de DNS: resolvectl status o cat /etc/resolv.conf; pruebe con dig o nslookup.
5. Nunca cambie la conexión que utiliza el propio agente sin una alternativa; prefiera añadir un nuevo perfil de conexión.
Dificultades: un país de Wi-Fi incorrecto deshabilita algunos canales; redes de 5 GHz no visibles en adaptadores antiguos; un portal cautivo (hotel, escuela) que requiere un inicio de sesión en el navegador por parte del usuario.
