title: Preconfigure a headless Pi before first boot
keywords: headless raspberry pi kurulum, ilk acilista ssh wifi, ekransiz pi ayarlama
1. Use Raspberry Pi Imager to write the OS image and set wifi credentials and SSH access in advanced options.
2. Alternatively, add files directly to the boot partition from another computer before first boot.
3. Boot the Pi and connect over SSH once it appears on the network.
4. Check the router's connected device list if the Pi's address isn't known in advance.
Pitfalls: a wifi password with special characters can be misread if typed manually instead of using the imager's configuration screen.
