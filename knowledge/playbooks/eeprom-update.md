title: Update the Pi 4 bootloader and boot from USB
keywords: eeprom, bootloader, usb boot, ssd boot, boot order, firmware update, rpi-eeprom
1. Check the bootloader with sudo rpi-eeprom-update; apply updates with sudo rpi-eeprom-update -a and reboot.
2. Change the boot order with sudo rpi-eeprom-config --edit (BOOT_ORDER=0xf41 tries SD then USB).
3. For USB SSD boot, copy the system with the SD Card Copier or write the image directly to the SSD.
4. Use a quality USB-SATA adapter and enough power; many boot problems are adapter or power issues.
Pitfalls: interrupting an EEPROM update; cheap adapters that fail with UAS.
