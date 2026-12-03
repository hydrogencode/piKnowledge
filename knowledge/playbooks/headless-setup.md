title: Set up a Pi without screen and keyboard
keywords: headless, ekransız, monitörsüz, no monitor, no keyboard, klavyesiz, uzaktan kurulum
1. Use Raspberry Pi Imager's settings (hostname, user, Wi-Fi, SSH) before writing the card, or the WHand USB setup.
2. Find the Pi on the network by its host name (mDNS) or in the router's device list.
3. Connect with SSH, or turn on VNC for a desktop view.
4. Without a monitor, force a desktop resolution for VNC in raspi-config so the desktop is not tiny.
Pitfalls: Wi-Fi country not set; expecting the old empty 'ssh' file method on new images without a user configured.
