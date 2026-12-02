title: Images: create, edit, convert
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. Pillow (python3-pil) for drawing, cropping and text; ImageMagick (convert or magick) for quick command line edits.
2. Check the size first (identify FILE or Image.open().size) so crops and positions stay inside the picture.
3. Resize keeping the aspect ratio; for thumbnails 1280x720 is the common YouTube size.
4. Text on images: use a real TTF font file and enough contrast (outline or a dark box behind light text).
5. Look at the result (view the image) before saying done.
Pitfalls: ImageMagick's import command takes screenshots and can hang without a display; very large images use a lot of memory on a Pi.
