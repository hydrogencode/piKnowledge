title: Boot configuration in config.txt
keywords: config.txt, boot config, overclock, hdmi ayarı, display settings, gpu memory, dtoverlay, firmware ayarı
1. On Bookworm the file is /boot/firmware/config.txt (older: /boot/config.txt).
2. Make a backup copy before editing; a bad setting can stop the Pi from booting.
3. Enable hardware with dtoverlay lines (for example dtoverlay=gpio-fan,gpiopin=14,temp=60000).
4. HDMI problems: hdmi_force_hotplug=1 and hdmi_group/hdmi_mode for fixed modes on older firmware.
5. Changes apply after a reboot; ask the user before rebooting.
Pitfalls: overclocking without cooling or a good supply; editing the wrong file on Bookworm.
