source: a10f0dca3e14
title: Görseller: oluşturma, düzenleme, dönüştürme
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. Çizim, kırpma ve metin için Pillow (python3-pil); hızlı komut satırı düzenlemeleri için ImageMagick (convert veya magick).
2. Kırpmaların ve konumların resim içinde kalması için önce boyutu kontrol edin (identify DOSYA veya Image.open().size).
3. En boy oranını koruyarak yeniden boyutlandırın; küçük resimler (thumbnail) için 1280x720 yaygın YouTube boyutudur.
4. Görseller üzerindeki metinler: gerçek bir TTF yazı tipi dosyası ve yeterli kontrast (açık renkli metnin arkasında ana hat veya koyu bir kutu) kullanın.
5. Bitti demeden önce sonucu inceleyin (görseli görüntüleyin).
Tuzaklar: ImageMagick'in import komutu ekran görüntüsü alır ve ekran olmadan donabilir; çok büyük görseller Pi üzerinde çok fazla bellek kullanır.
