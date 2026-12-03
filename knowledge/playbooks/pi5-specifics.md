title: Raspberry Pi 5 differences
keywords: raspberry pi 5, pi 5, pcie, nvme, pi5 fan, active cooler
1. The Pi 5 needs a 5 V 5 A supply for full USB current; with less it limits USB power.
2. Use the Active Cooler or case fan; the fan connector is on the board.
3. NVMe SSDs connect through a PCIe HAT; boot order is set in the bootloader config.
4. The GPIO chip changed: use gpiozero or libgpiod, not the old RPi.GPIO library.
Pitfalls: old GPIO libraries failing on Pi 5.
