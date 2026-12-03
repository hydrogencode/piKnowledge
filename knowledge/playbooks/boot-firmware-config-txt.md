title: Configure hardware with /boot/firmware/config.txt
keywords: config txt ayarlari, boot firmware dizini, kamera overlay etkinlestirme, bookworm boot ayari
1. Edit /boot/firmware/config.txt to enable overlays for hardware like cameras and displays.
2. Add dtoverlay lines for specific hats or peripherals following their documentation.
3. Reboot after editing, since config.txt changes only take effect at the next boot.
4. Keep a backup of the original file before making changes, in case something needs reverting.
Pitfalls: a typo in an overlay name can prevent the system from booting into a usable display; keep SSH access as a fallback.
