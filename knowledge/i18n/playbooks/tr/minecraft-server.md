source: 1f434370b523
title: Raspberry Pi üzerinde Minecraft Java sunucusu çalıştırma
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Java 21'i yükleyin: sudo apt-get install -y openjdk-21-jre-headless; java -version ile kontrol edin.
2. Bir klasör oluşturun (örneğin ~/mcserver) ve resmi Paper indirmelerinden (veya resmi vanilla sunucu jar dosyasından) sunucu jar dosyasını alın. Dosyayı file NAME ile kontrol edin; HTML değil, bir Java arşivi olmalıdır.
3. İlk başlatma: java -Xms1G -Xmx2G -jar server.jar --nogui. Duracak ve eula.txt dosyasını yazacaktır. Kullanıcı EULA'yı kabul etmelidir; yalnızca kullanıcı kabul ettiğinde eula=true olarak ayarlayın.
4. server.properties içindeki ayarlar: Pi üzerinde view-distance 6 ila 8 ve simulation-distance 4 ila 6; online-mode=true hesapların doğrulanmasını sağlar.
5. Restart=on-failure ve WorkingDirectory ayarlanmış bir systemd servisi olarak çalıştırın, böylece önyüklemeden sonra başlar; hataları journalctl -u NAME ile okuyun.
6. Eklentiler (Paper): .jar dosyalarını plugins/ içine koyun ve yeniden başlatın; hatalar için günlüğü kontrol edin.
7. Aynı ağdaki oyuncular Pi'nin yerel adresi ve 25565 portu ile katılır; internetten erişmek için port yönlendirme veya bir tünel gerekir.
Tuzaklar: belleğin tükenmesi (-Xmx, Pi'nin RAM'i için çok yüksek); sunucuyu öldürmekten kaynaklanan dünya bozulması (stop komutunu kullanın); yük altında zayıf güç kaynağı.
