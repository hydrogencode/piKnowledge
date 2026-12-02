source: a6155d7cec68
title: Raspberry Pi Kamera und USB-Webcams
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. Überprüfen, was angeschlossen ist: rpicam-hello --list-cameras (ältere Systeme: libcamera-hello) für die Pi-Kamera; v4l2-ctl --list-devices oder ls /dev/video* für USB-Webcams.
2. Foto mit der Pi-Kamera: rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (ältere: libcamera-still).
3. Video mit der Pi-Kamera: rpicam-vid -t 10000 -o clip.h264, dann umwandeln: ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4.
4. USB-Webcam-Foto: fswebcam -r 1280x720 --no-banner photo.jpg, oder ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg.
5. Zeitraffer: Nehmen Sie alle N Sekunden ein Foto in einer Schleife mit einem Zeitstempel im Namen auf und fügen Sie sie dann mit ffmpeg -framerate 24 -pattern_type glob -i '*.jpg' zusammen.
6. Betrachten Sie das Foto anschließend, um sicherzustellen, dass es nicht schwarz oder unscharf ist.
Fallstricke: Kamerakabel falsch herum oder nicht aktiviert; die Kamera ist belegt, wenn ein anderes Programm sie verwendet; sehr dunkle erste Bilder (warten mit -t).
