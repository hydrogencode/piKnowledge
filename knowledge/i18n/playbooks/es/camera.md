source: a6155d7cec68
título: Cámara de Raspberry Pi y webcams USB
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. Comprueba qué hay conectado: rpicam-hello --list-cameras (sistemas antiguos: libcamera-hello) para la cámara de la Pi; v4l2-ctl --list-devices o ls /dev/video* para webcams USB.
2. Foto con la cámara de la Pi: rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (antiguo: libcamera-still).
3. Vídeo con la cámara de la Pi: rpicam-vid -t 10000 -o clip.h264, luego conviértelo: ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4.
4. Foto con webcam USB: fswebcam -r 1280x720 --no-banner photo.jpg, o ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg.
5. Timelapse: toma una foto cada N segundos en un bucle con un nombre con marca de tiempo, luego únelas con ffmpeg -framerate 24 -pattern_type glob -i '*.jpg'.
6. Mira la foto después para comprobar que no esté negra o borrosa.
Dificultades: cable de la cámara invertido o no habilitado; la cámara está ocupada si otro programa la usa; primeros fotogramas muy oscuros (espera con -t).
