title: Remove an image background
keywords: arka plan sil, remove background, dekupe, transparent background, şeffaf
1. rembg (Python) removes backgrounds with a neural model; it is slow and memory heavy on a Pi.
2. For simple plain backgrounds, ImageMagick fuzz and transparent options are faster.
3. Save as PNG to keep transparency.
Pitfalls: running out of memory on 1 GB Pis.
