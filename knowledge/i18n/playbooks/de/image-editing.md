source: a10f0dca3e14
title: Bilder: erstellen, bearbeiten, konvertieren
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. Pillow (python3-pil) zum Zeichnen, Zuschneiden und für Text; ImageMagick (convert oder magick) für schnelle Befehlszeilenbearbeitungen.
2. Überprüfen Sie zuerst die Größe (identify FILE oder Image.open().size), damit Zuschnitte und Positionen innerhalb des Bildes bleiben.
3. Ändern Sie die Größe unter Beibehaltung des Seitenverhältnisses; für Thumbnails ist 1280x720 die übliche YouTube-Größe.
4. Text auf Bildern: Verwenden Sie eine echte TTF-Schriftartdatei und ausreichend Kontrast (Umriss oder ein dunkler Kasten hinter hellem Text).
5. Betrachten Sie das Ergebnis (sehen Sie sich das Bild an), bevor Sie sagen, dass es fertig ist.
Fallstricke: Der Befehl import von ImageMagick macht Screenshots und kann ohne Display hängen bleiben; sehr große Bilder verbrauchen viel Arbeitsspeicher auf einem Pi.
