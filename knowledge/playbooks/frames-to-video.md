title: Make a video from images
keywords: resimlerden video, image sequence, kareleri birleştir
1. Name images in order, then -framerate 24 -i img_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4.
2. Use -pattern_type glob for unnumbered names.
Pitfalls: missing yuv420p making it unplayable on phones.
