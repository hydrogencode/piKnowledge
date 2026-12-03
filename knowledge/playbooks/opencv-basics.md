title: Image processing with OpenCV
keywords: opencv, cv2, görüntü işleme, image processing, kenar bulma, edge detection, renk algıla
1. Install python3-opencv from apt (faster than pip on a Pi).
2. Read with cv2.imread, process, save with cv2.imwrite; colors are BGR, not RGB.
3. Use small images for speed on a Pi.
4. Without a display, save results to files instead of cv2.imshow.
Pitfalls: BGR vs RGB confusion; imshow without a display.
