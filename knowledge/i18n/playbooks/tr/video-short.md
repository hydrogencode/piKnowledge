source: 1f2f493f2836
title: Kısa video yapın (YouTube Short, Reels, TikTok)
keywords: video, short, shorts, reels, tiktok, clip, montage, edit video, video yap, video oluştur, kısa video, montaj, klip, vertical, dikey, видео, 视频, 動画, vidéo, vídeo
1. Önce içeriğe karar verin: ne gösterilecek, ne kadar süreyle (15 ila 60 saniye), hangi ruh hali. Kısa bir plan yazın.
2. Gerçek görüntü alın: ekran kaydı, kamera klipleri veya gerçek görseller. İçerik olarak asla test kalıpları veya rastgele renkli kareler kullanmayın.
3. Dikey format 1080x1920 veya 720x1280'dir (9:16). 16:9 görüntülerden crop=ih*9/16:ih,scale=720:1280 kullanın.
4. Müzik: başlığa değil, içeriğin ruh haline (sakin, enerjik, epik) uyan gerçek bir müzik dosyası kullanın. Saf bir sinüs tonu müzik değildir. -stream_loop -1 ile döngüye sokun ve -shortest ile bitirin. Giriş ve çıkışta sesi alçaltıp yükseltin (fade in ve fade out).
5. Seslendirme (isteğe bağlı): espeak-ng veya bir TTS aracı bir WAV oluşturur; amix ile müziği sesin altında yaklaşık yüzde 20 ses seviyesinde tutun.
6. Metin (isteğe bağlı): açık bir fontfile ile, büyük ve güvenli orta alanın içinde drawtext kullanın.
7. Dışa aktarma: -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart.
8. Tamam demeden önce kontrol edin: ffprobe süresi, volumedetect (mean_volume -90 dB'in çok üzerinde), birkaç durağan kare doğru görünüyor, hızlı yanıp sönme yok (saniyede 3'ten fazla yanıp sönme yok).
9. Kullanıcının Masaüstü'ne anlaşılır bir adla kaydedin ve bir oynatıcıda açın.
Tuzaklar: sessiz ses parçası; donmuş resim; yanıp sönen renkler; yanlış en boy oranı; var olan ancak birkaç bayt boyuta sahip bir dosya.
