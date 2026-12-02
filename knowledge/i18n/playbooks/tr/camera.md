source: a6155d7cec68
title: Raspberry Pi kamera ve USB web kameraları
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. Nelerin bağlı olduğunu kontrol edin: Pi kamera için rpicam-hello --list-cameras (eski sistemler: libcamera-hello); USB web kameraları için v4l2-ctl --list-devices veya ls /dev/video*.
2. Pi kamera ile fotoğraf: rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (eski: libcamera-still).
3. Pi kamera ile video: rpicam-vid -t 10000 -o clip.h264, ardından dönüştürün: ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4.
4. USB web kamerası fotoğrafı: fswebcam -r 1280x720 --no-banner photo.jpg veya ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg.
5. Timelapse: Döngü içinde her N saniyede bir zaman damgalı isimle fotoğraf çekin, ardından ffmpeg -framerate 24 -pattern_type glob -i '*.jpg' ile birleştirin.
6. Siyah veya bulanık olmadığını kontrol etmek için fotoğrafı daha sonra inceleyin.
Pitfalls: kamera kablosu ters veya etkinleştirilmemiş; başka bir program kullanıyorsa kamera meşguldür; çok karanlık ilk kareler (-t ile bekleyin).
