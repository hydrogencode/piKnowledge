title: Use the current rpicam-* camera commands
keywords: rpicam-still rpicam-vid, libcamera komutlari, raspistill yerine, kamera komutlari bookworm
1. Use rpicam-still to capture a single photo from a connected camera module.
2. Use rpicam-vid to record video instead of the older raspivid command.
3. Pass options like --width, --height and --timeout to control resolution and capture duration.
4. Check rpicam-hello first to confirm the camera is detected before scripting a full capture.
Pitfalls: scripts written for the old raspistill and raspivid commands need updating, since those tools are no longer the default on current releases.
