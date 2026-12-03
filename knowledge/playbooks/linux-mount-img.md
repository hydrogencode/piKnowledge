title: Look inside a disk image
keywords: img dosyası aç, imaj içine bak, losetup
1. losetup -Pf --show file.img creates loop partitions; mount the one you need.
Pitfalls: forgetting to detach with losetup -d.
