source: a6155d7cec68
title: Камера Raspberry Pi и USB-веб-камеры
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. Проверьте подключенные устройства: rpicam-hello --list-cameras (в старых системах: libcamera-hello) для камеры Pi; v4l2-ctl --list-devices или ls /dev/video* для USB-веб-камер.
2. Фото с камеры Pi: rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (в старых: libcamera-still).
3. Видео с камеры Pi: rpicam-vid -t 10000 -o clip.h264, затем упакуйте его: ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4.
4. Фото с USB-веб-камеры: fswebcam -r 1280x720 --no-banner photo.jpg или ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg.
5. Таймлапс: делайте фото каждые N секунд в цикле с именем, содержащим временную метку, затем объедините их с помощью ffmpeg -framerate 24 -pattern_type glob -i '*.jpg'.
6. Просмотрите полученное фото, чтобы убедиться, что оно не черное и не размытое.
Подводные камни: кабель камеры перевернут или не включен; камера занята, если ее использует другая программа; очень темные первые кадры (подождите с помощью -t).
