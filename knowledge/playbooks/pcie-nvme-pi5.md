title: Add an NVMe SSD to a Raspberry Pi 5
keywords: pi 5 nvme, pcie ssd pi, hizli depolama raspberry, m2 ssd kurulumu
1. Attach a PCIe-to-NVMe adapter hat that matches the Pi 5's connector.
2. Enable PCIe support in the firmware configuration if it is not already active.
3. Partition and format the NVMe drive, then clone or reinstall the OS onto it.
4. Update the bootloader configuration so the Pi boots from the NVMe drive instead of the SD card.
Pitfalls: not every adapter hat supplies enough power for every SSD; check compatibility before buying.
