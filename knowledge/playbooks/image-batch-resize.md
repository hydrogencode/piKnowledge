title: Resize many images at once
keywords: toplu resim boyutlandır, batch resize, fotoğraf küçült, resize images
1. ImageMagick: mogrify -path out -resize 1600x1600 *.jpg (keeps aspect, writes to out).
2. Pillow in a loop for more control.
3. Keep originals; write results to a separate folder.
Pitfalls: mogrify without -path overwrites originals.
