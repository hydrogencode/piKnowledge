source: 1f2f493f2836
title: Hacer un video corto (YouTube Short, Reels, TikTok)
keywords: video, short, shorts, reels, tiktok, clip, montage, edit video, video yap, video oluştur, kısa video, montaj, klip, vertical, dikey, видео, 视频, 動画, vidéo, vídeo
1. Decide el contenido primero: qué se muestra, cuánto dura (de 15 a 60 segundos), qué ambiente tiene. Escribe un plan breve.
2. Consigue material real: una grabación de pantalla, clips de cámara o imágenes reales. Nunca uses patrones de prueba o fotogramas de colores aleatorios como contenido.
3. El formato vertical es 1080x1920 o 720x1280 (9:16). Para material en 16:9 usa crop=ih*9/16:ih,scale=720:1280.
4. Música: usa un archivo de música real que coincida con el ambiente del contenido (tranquilo, enérgico, épico), no con el título. Un tono sinusoidal puro no es música. Repítelo con -stream_loop -1 y termina con -shortest. Aplica fundido de entrada y salida.
5. Voz (opcional): espeak-ng o una herramienta de TTS genera un WAV; mantén la música a un 20 por ciento de volumen aproximadamente debajo de la voz con amix.
6. Texto (opcional): drawtext con un archivo de fuente explícito, grande y dentro del área central segura.
7. Exportar: -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart.
8. Comprueba antes de decir que has terminado: duración con ffprobe, volumedetect (mean_volume muy por encima de -90 dB), unos cuantos fotogramas estáticos se ven bien, sin parpadeos rápidos (no más de 3 destellos por segundo).
9. Guárdalo en el Escritorio del usuario con un nombre claro y ábrelo en un reproductor.
Errores comunes: pista de audio silenciosa; imagen congelada; colores parpadeantes; relación de aspecto incorrecta; un archivo que existe pero ocupa unos pocos bytes.
