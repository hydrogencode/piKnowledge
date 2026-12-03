title: Infrared remote control receive and send
keywords: kızılötesi, infrared, ir remote, kumanda, tv kumandası, lirc, ir receiver
1. Enable the overlay: dtoverlay=gpio-ir,gpio_pin=17 (receive) and dtoverlay=gpio-ir-tx,gpio_pin=18 (send).
2. Install ir-keytable and test with ir-keytable -t to see codes.
3. Send codes with ir-ctl.
4. Many TVs use NEC or RC5 protocols.
Pitfalls: receiver module voltage; weak IR LED without a transistor.
