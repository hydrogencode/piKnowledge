title: Give the Pi a fixed address
keywords: sabit ip, static ip, ip adresi sabitle, dhcp reservation, ip değişiyor
1. Best: a DHCP reservation in the router for the Pi's MAC address.
2. On the Pi (NetworkManager): nmcli connection modify NAME ipv4.method manual ipv4.addresses ADDR/24 ipv4.gateway GW ipv4.dns DNS, then bring it up.
3. Choose an address outside the router's DHCP range.
4. Make sure you can still reach the Pi before closing the old connection.
Pitfalls: address conflicts; cutting the connection the agent uses.
