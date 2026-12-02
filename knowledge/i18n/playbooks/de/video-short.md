source: 1f2f493f2836
title: Erstelle ein kurzes Video (YouTube Short, Reels, TikTok)
keywords: video, short, shorts, reels, tiktok, clip, montage, edit video, video yap, video oluştur, kısa video, montaj, klip, vertical, dikey, видео, 视频, 動画, vidéo, vídeo
1. Lege zuerst den Inhalt fest: was gezeigt wird, wie lange (15 bis 60 Sekunden), welche Stimmung. Schreibe einen kurzen Plan.
2. Besorge echtes Material: eine Bildschirmaufnahme, Kamera-Clips oder echte Bilder. Verwende niemals Testbilder oder zufällig gefärbte Frames als Inhalt.
3. Das vertikale Format ist 1080x1920 oder 720x1280 (9:16). Verwende bei 16:9-Material crop=ih*9/16:ih,scale=720:1280.
4. Musik: Verwende eine echte Musikdatei, die zur Stimmung des Inhalts passt (ruhig, energiegeladen, episch), nicht zum Titel. Ein reiner Sinuston ist keine Musik. Loope sie mit -stream_loop -1 und beende sie mit -shortest. Blende sie ein und aus.
5. Stimme (optional): espeak-ng oder ein TTS-Tool erstellt eine WAV; halte die Musik mit amix bei etwa 20 Prozent Lautstärke unter der Stimme.
6. Text (optional): drawtext mit einer expliziten fontfile, groß und innerhalb des sicheren mittleren Bereichs.
7. Exportieren: -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart.
8. Überprüfe vor dem Abschluss: ffprobe-Dauer, volumedetect (mean_volume deutlich über -90 dB), einige Standbilder sehen korrekt aus, kein schnelles Blinken (nicht mehr als 3 Blitze pro Sekunde).
9. Speichere es mit einem klaren Namen auf dem Desktop des Benutzers und öffne es in einem Player.
Fallstricke: stumme Audiospur; eingefrorenes Bild; blinkende Farben; falsches Seitenverhältnis; eine Datei, die zwar existiert, aber nur wenige Bytes groß ist.
