title: Stream the camera on the local network
keywords: kamera yayını, camera stream, canlı kamera, live camera, mjpeg, webcam stream, izle
1. picamera2 has an MJPEG streaming example that serves frames on a local port; open it in a browser on the same network.
2. For USB webcams, ffmpeg or mjpg-streamer can serve MJPEG.
3. Keep resolution modest (640x480 or 1280x720) for smooth streaming on a Pi.
4. Do not expose the stream to the internet without a password and HTTPS.
Pitfalls: high CPU at full resolution; open stream on the internet.
