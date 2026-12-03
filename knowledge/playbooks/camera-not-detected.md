title: Camera not detected
keywords: kamera algılanmıyor, camera not found, no cameras available, kamera çalışmıyor
1. rpicam-hello --list-cameras; nothing listed means hardware or config.
2. Reseat the ribbon cable with the contacts facing the right way (power off first).
3. Camera auto-detect should be on (camera_auto_detect=1 in config.txt).
4. USB webcams: check lsusb and ls /dev/video*.
Pitfalls: cable reversed; old legacy camera setting on.
