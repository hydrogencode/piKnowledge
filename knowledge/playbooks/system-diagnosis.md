title: Diagnose crashes, slowness and hardware problems on a Pi
keywords: slow, yavaş, crash, çöktü, donuyor, freeze, overheat, ısınma, sıcaklık, voltage, power, güç, disk error, input/output error, hata, sistem bilgisi, system info, diagnose, teşhis, sistem bilgi, system information, depolama, disk, storage, partition, bölüm, ram, bellek, memory
1. Temperature: vcgencmd measure_temp. Above 80 C the Pi throttles; without a fan heavy jobs should pause.
2. Power: vcgencmd get_throttled. 0x0 is fine; 0x1 under-voltage now; 0x10000 or 0x50000 means it happened since boot. Fix with a 5 V 3 A supply and a short cable.
3. Disk and USB: dmesg | grep -i -E 'i/o error|reset|voltage|uas'. Errors with a USB SSD usually mean weak power or a bad adapter.
4. Memory: free -h and the biggest processes with ps aux --sort=-%mem | head. Disk space: df -h /.
5. Services: systemctl --failed and journalctl -p err -b --no-pager | tail -50.
6. Report findings in plain words with the numbers, and the one most likely cause first.
Pitfalls: blaming software for power problems; filling the disk with logs or videos; running several heavy programs at once.
