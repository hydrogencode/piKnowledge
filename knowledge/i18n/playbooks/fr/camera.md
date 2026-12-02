source: a6155d7cec68
titre: Caméra Raspberry Pi et webcams USB
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. Vérifiez ce qui est connecté : rpicam-hello --list-cameras (anciens systèmes : libcamera-hello) pour la caméra Pi ; v4l2-ctl --list-devices ou ls /dev/video* pour les webcams USB.
2. Photo avec la caméra Pi : rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (ancien : libcamera-still).
3. Vidéo avec la caméra Pi : rpicam-vid -t 10000 -o clip.h264, puis convertissez-la : ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4.
4. Photo avec webcam USB : fswebcam -r 1280x720 --no-banner photo.jpg, ou ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg.
5. Timelapse : prenez une photo toutes les N secondes dans une boucle avec un nom horodaté, puis assemblez avec ffmpeg -framerate 24 -pattern_type glob -i '*.jpg'.
6. Regardez la photo ensuite pour vérifier qu'elle n'est pas noire ou floue.
Pièges : câble de caméra inversé ou non activé ; la caméra est occupée si un autre programme l'utilise ; premières images très sombres (attendez avec -t).
