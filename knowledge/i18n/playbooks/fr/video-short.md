source: 1f2f493f2836
title: Créez une courte vidéo (YouTube Short, Reels, TikTok)
keywords: video, short, shorts, reels, tiktok, clip, montage, edit video, video yap, video oluştur, kısa video, montaj, klip, vertical, dikey, видео, 视频, 動画, vidéo, vídeo
1. Décidez d'abord du contenu : ce qui est affiché, la durée (15 à 60 secondes), l'ambiance. Rédigez un plan court.
2. Obtenez de vraies images : un enregistrement d'écran, des clips de caméra ou de vraies images. N'utilisez jamais de mires de test ou de cadres de couleurs aléatoires comme contenu.
3. Le format vertical est 1080x1920 ou 720x1280 (9:16). À partir de séquences 16:9, utilisez crop=ih*9/16:ih,scale=720:1280.
4. Musique : utilisez un vrai fichier musical qui correspond à l'ambiance du contenu (calme, énergique, épique), pas au titre. Un son pur sinusoïdal n'est pas de la musique. Bouclez-le avec -stream_loop -1 et terminez avec -shortest. Faites un fondu entrant et sortant.
5. Voix (optionnel) : espeak-ng ou un outil de TTS crée un fichier WAV ; maintenez la musique à environ 20 pour cent du volume sous la voix avec amix.
6. Texte (optionnel) : drawtext avec un fichier de police explicite, grand et à l'intérieur de la zone centrale sûre.
7. Exportation : -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart.
8. Vérifiez avant de déclarer terminé : durée ffprobe, volumedetect (mean_volume bien au-dessus de -90 dB), quelques images fixes correctes, pas de flashs rapides (pas plus de 3 flashs par seconde).
9. Enregistrez sur le Bureau de l'utilisateur avec un nom clair et ouvrez-le dans un lecteur.
Pièges : piste audio muette ; image figée ; couleurs clignotantes ; mauvais rapport de format ; un fichier qui existe mais ne fait que quelques octets.
