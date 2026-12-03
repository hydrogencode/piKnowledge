title: Work with ISO and disc images
keywords: iso, disk imajı, iso aç, mount iso, dvd
1. Mount an ISO read-only: sudo mount -o loop,ro file.iso /mnt/iso.
2. Extract with 7z x file.iso.
3. Write OS images to cards with Raspberry Pi Imager (the user picks the target disk).
Pitfalls: writing to the wrong disk.
