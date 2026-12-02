source: de67aa374cad
title: Dosyaları düzenle, bul ve temizle
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. Değiştirmeden önce incele: neler olduğunu listele (ls -la, find DIR -maxdepth 2, du -sh *) ve birçok değişiklik için planı göster.
2. Kısa bir betik ile türüne veya tarihine göre klasörlere taşı; önce ne yapacağını yazdır (dry run), sonra uygula.
3. Kullanıcının dosyalarını asla sorulmadan silme; şüpheli dosyaları to-delete adlı bir klasöre taşı.
4. Kopyaları isme göre değil, sağlama toplamına (sha256sum) göre bul.
5. Toplu olarak dikkatlice yeniden adlandır: uzantıları koru, üzerine yazmaktan kaçın (mv -n).
6. Sonunda neyin değiştiğini (sayılar ve klasörler) özetle.
Pitfalls: dosya isimlerindeki boşluklar; gizli dosyalar; aynı isimli dosyaların üzerine yazılması.
