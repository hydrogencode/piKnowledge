source: a6155d7cec68
标题：树莓派摄像头和 USB 网络摄像头
keywords: kamera, camera, webcam, fotoğraf çek, take photo, picture, foto, timelapse, video kaydet, record video, libcamera, rpicam, görüntü al
1. 检查连接设备：使用 rpicam-hello --list-cameras（旧系统：libcamera-hello）查看树莓派摄像头；使用 v4l2-ctl --list-devices 或 ls /dev/video* 查看 USB 网络摄像头。
2. 使用树莓派摄像头拍照：rpicam-still -o photo.jpg --width 1920 --height 1080 -t 1000（旧版本：libcamera-still）。
3. 使用树莓派摄像头录像：rpicam-vid -t 10000 -o clip.h264，然后进行封装：ffmpeg -framerate 30 -i clip.h264 -c copy clip.mp4。
4. USB 网络摄像头拍照：fswebcam -r 1280x720 --no-banner photo.jpg，或者使用 ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 photo.jpg。
5. 延时摄影：在循环中每隔 N 秒拍摄一张带有时间戳名称的照片，然后使用 ffmpeg -framerate 24 -pattern_type glob -i '*.jpg' 进行合并。
6. 事后查看照片，确认其没有变黑或模糊。
陷阱：摄像头排线接反或未启用；如果其他程序正在使用，摄像头会显示忙碌；首帧画面过暗（请使用 -t 参数等待）。
