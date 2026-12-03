title: Everything is slow because of the SD card
keywords: sd kart yavaş, slow storage, disk yavaş, io wait
1. High iowait in top means the disk is the bottleneck.
2. Use an A1/A2 rated card or boot from a USB SSD.
3. Reduce writes: move logs to RAM (log2ram) and avoid swapping.
Pitfalls: cheap cards.
