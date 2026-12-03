title: Detect objects with the camera
keywords: nesne tanıma, object detection, yolo, tensorflow lite, kamera ai, insan algılama
1. Use a small TFLite or ONNX model (for example MobileNet SSD) with picamera2 frames.
2. Run at low resolution for speed; a Pi 5 or an AI accelerator helps a lot.
3. Draw boxes and save annotated frames to check results.
Pitfalls: full-size models too slow.
