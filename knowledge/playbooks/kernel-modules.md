title: Load kernel modules and drivers
keywords: kernel modül, modprobe, sürücü yükle, driver, lsmod
1. List loaded modules with lsmod; load with sudo modprobe NAME.
2. Load at boot by adding the name to a file in /etc/modules-load.d.
3. Device tree overlays in config.txt enable many Pi drivers.
Pitfalls: modules for a different kernel.
