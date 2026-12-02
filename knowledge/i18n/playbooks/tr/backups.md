source: 49d00160f299
title: Dosyaları yedekleyin ve eski yedekleri düzenli tutun
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. Bir yansıma için rsync -a --delete KAYNAK/ HEDEF/ komutunu kullanın veya tarihli arşivler oluşturun: tar czf backup-$(date +%F).tar.gz KLASÖR.
2. Yedekleri başka bir diske veya başka bir bilgisayara kaydedin; aynı SD kart üzerindeki bir yedek, kartla birlikte kaybolur.
3. Eski arşivleri yaşlarına göre silmek için find HEDEF -name 'backup-*.tar.gz' -mtime +7 -delete komutunu kullanın (önce -delete olmadan find komutunu kontrol edin).
4. Bir systemd zamanlayıcısı ile her gece çalıştırın (zamanlanmış görevler kılavuzuna bakın).
5. Bir kez geri yükleme testi yapın: bir arşivi geçici bir klasöre açın ve birkaç dosyayı karşılaştırın.
Pitfalls: rsync komutunda eksik bir eğik çizgi klasörü kendi içine kopyalar; diski doldurmak; yedekleme klasörünü kendi içine yedeklemek.
