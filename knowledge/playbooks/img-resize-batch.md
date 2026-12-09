title: Resize many images
keywords: resimleri küçült toplu, fotoğraf boyutlandır
1. mogrify -path out -resize 1600x1600 *.jpg keeps originals untouched.
Pitfalls: overwriting originals.
