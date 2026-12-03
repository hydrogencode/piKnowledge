title: Read hardware messages
keywords: dmesg, donanım hatası, kernel log
1. dmesg -T --level=err,warn shows recent problems with times; journalctl -k for the kernel log.
Pitfalls: ignoring undervoltage lines.
