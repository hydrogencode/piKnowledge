title: Reboot automatically when the Pi hangs
keywords: watchdog, donunca yeniden başlat, otomatik reboot
1. Enable the hardware watchdog with RuntimeWatchdogSec in systemd's system.conf.
2. Use carefully: frequent reboots hide real problems.
Pitfalls: reboot loops.
