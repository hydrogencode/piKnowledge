source: a6155d7cec68
title: Raspberry PiカメラおよびUSBウェブカメラ
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. 接続状況の確認: Piカメラの場合は rpicam-hello --list-cameras (古いシステムでは libcamera-hello)、USBウェブカメラの場合は v4l2-ctl --list-devices または ls /dev/video* を実行します。
2. Piカメラでの写真撮影: rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000 (古いシステムでは libcamera-still) を実行します。
3. Piカメラでの動画撮影: rpicam-vid -t 10000 -o clip.h264 で撮影し、ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4 で変換します。
4. USBウェブカメラでの写真撮影: fswebcam -r 1280x720 --no-banner photo.jpg、または ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg を実行します。
5. タイムラプス: ループ内でN秒ごとにタイムスタンプ付きの名前で写真を撮影し、ffmpeg -framerate 24 -pattern_type glob -i '*.jpg' で結合します。
6. 撮影後に写真を確認し、真っ暗だったりぼやけていないかチェックします。
Pitfalls: カメラケーブルが逆向きか無効になっている、他のプログラムが使用中でカメラがビジー状態、最初のフレームが非常に暗い（-tで待機してください）。
