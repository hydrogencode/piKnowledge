title: Raspberry Pi camera and USB webcams
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. Check what is connected: rpicam-hello --list-cameras (older systems: libcamera-hello) for the Pi camera; v4l2-ctl --list-devices or ls /dev/video* for USB webcams.
2. Photo with the Pi camera: rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (older: libcamera-still).
3. Video with the Pi camera: rpicam-vid -t 10000 -o clip.h264, then wrap it: ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4.
4. USB webcam photo: fswebcam -r 1280x720 --no-banner photo.jpg, or ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg.
5. Timelapse: take a photo every N seconds in a loop with a timestamped name, then join with ffmpeg -framerate 24 -pattern_type glob -i '*.jpg'.
6. Look at the photo afterwards to check it is not black or blurred.
Pitfalls: camera cable reversed or not enabled; the camera is busy if another program uses it; very dark first frames (wait with -t).
