source: a10f0dca3e14
title: Imágenes: crear, editar, convertir
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. Pillow (python3-pil) para dibujar, recortar y texto; ImageMagick (convert o magick) para ediciones rápidas desde la línea de comandos.
2. Comprueba primero el tamaño (identify FILE o Image.open().size) para que los recortes y posiciones se mantengan dentro de la imagen.
3. Cambia el tamaño manteniendo la relación de aspecto; para miniaturas, 1280x720 es el tamaño común de YouTube.
4. Texto en imágenes: usa un archivo de fuente TTF real y suficiente contraste (contorno o un cuadro oscuro detrás de texto claro).
5. Mira el resultado (visualiza la imagen) antes de decir que has terminado.
Dificultades: El comando import de ImageMagick toma capturas de pantalla y puede bloquearse sin una pantalla; las imágenes muy grandes consumen mucha memoria en una Pi.
