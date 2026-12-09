source: 5e72a2719414
title: Küçük bir oynanabilir oyun yapın
keywords: oyun yap, make a game, yılan, snake, tetris, pong, flappy, platform oyunu, pygame, oyun yaz, game, mini oyun
1. Masaüstü oyunu için pygame (python3-pygame) kullanın; tarayıcı oyunu için canvas ve JavaScript içeren tek bir HTML dosyası kullanın.
2. Döngüyü basit tutun: olayları yönetin, güncelleyin, çizin, clock.tick(60). Skoru ve yeniden başlatma seçeneği olan net bir oyun bitti ekranı gösterin.
3. Kontroller ekranda listelenmelidir (ok tuşları, boşluk). Küçük bir pencere ile başlayın (800x600).
4. Pencerenin görünmesi için masaüstü kullanıcısı olarak çalıştırın; gerçekten çalıştığını kontrol etmek için ekran görüntüsü alın.
5. Oynanabilir olduğunu söylemeden önce ekran kontrolü ile (tuşları basılı tutarak) birkaç saniye oynayarak test edin.
6. Kullanıcının bulabileceği bir yere kaydedin ve nasıl başlatacağını söyleyin.
Pitfalls: oyun çalışıyor ancak pencere ekransız ortamda root olarak açıldı; clock.tick olmadan çok hızlı; ilk çarpışmada çökme.
