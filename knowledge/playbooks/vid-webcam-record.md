title: Record from a USB webcam
keywords: webcam kaydı, usb kamera video
1. ffmpeg -f v4l2 -input_format mjpeg -video_size 1280x720 -i /dev/video0 out.mkv.
Pitfalls: raw formats limiting fps.
