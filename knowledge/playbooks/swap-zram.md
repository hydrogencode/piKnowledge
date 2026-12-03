title: More memory with swap or zram
keywords: swap, zram, bellek yetmiyor, out of memory, ram az, low memory, killed, memory, takas
1. Check memory and swap with free -h.
2. Raspberry Pi OS uses dphys-swapfile: set CONF_SWAPSIZE in /etc/dphys-swapfile, then sudo systemctl restart dphys-swapfile.
3. zram (compressed RAM) is faster than swap on SD cards: install zram-tools and set the size in /etc/default/zramswap.
4. Use swap as a safety net, not as a replacement for RAM; heavy swapping makes everything slow and wears the SD card.
5. If programs are killed with exit code 137, add swap or lower the program's memory use.
Pitfalls: very large swap files on a small SD card; expecting swap to make a 1 GB Pi run heavy desktop apps smoothly.
