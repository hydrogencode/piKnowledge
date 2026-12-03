title: Crop many images
keywords: resim kırp toplu, batch crop, kare kırp
1. ImageMagick mogrify -gravity center -crop WxH+0+0 +repage on a copy of the folder.
2. Pillow for custom rules.
Pitfalls: mogrify overwriting originals.
