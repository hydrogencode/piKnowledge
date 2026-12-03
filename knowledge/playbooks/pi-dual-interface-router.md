title: Use a Pi as a dedicated router with two network interfaces
keywords: pi router kurulumu, iki ag arayuzu, dahili harici ag ayrimi
1. Connect one network interface to the outside connection and another to the internal network.
2. Configure routing and network address translation between the two interfaces.
3. Set up firewall rules on the Pi to control traffic flowing between the internal and external sides.
4. Test thoroughly before relying on it as your only path to the internet.
Pitfalls: a misconfigured firewall rule on a Pi acting as your only router can cut off internet access for every device behind it at once.
