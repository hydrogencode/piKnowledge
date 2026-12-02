source: 73b0a92134d1
title: Web üzerinde bilgi bul ve raporla
keywords: bul, araştır, search, find out, look up, research, haber, news, hava durumu, weather, vikipedi, wikipedia, fiyat, price, döviz, exchange rate, güncel, latest, kimdir, internetten
1. Önce hızlı bir metin yolu tercih et: resmi bir API'ye veya sayfaya zaman aşımı ile curl -fsSL kullan, ardından metni oku (html ayrıştırma ile python veya yüklüyse w3m -dump).
2. Tarayıcıyı yalnızca sayfa JavaScript, oturum açma gerektirdiğinde veya kullanıcı ekranda görmek istediğinde kullan.
3. Asıl kaynağı oku; görev güncel bilgi istediğinde (hava durumu, fiyatlar, haberler, sürümler) asla hafızadan yanıt verme.
4. Sayıları, kaynağın verdiği şekilde, birimleriyle ve atıfta bulundukları zamanla tam olarak alıntıla.
5. Yanıtı kullanıcının dilinde, kısa ve kaynak adı ile ver; yalnızca istenirse bir dosyaya kaydet.
6. Bir site CAPTCHA gösterirse veya otomatik erişimi engellerse, başka bir resmi kaynak dene; yalnızca hiçbiri yoksa kullanıcıya sor.
Pitfalls: önbelleğe alınmış veya eski sayfalar; içerik zannedilen oturum açma duvarı; tarihlerin ve saat dilimlerinin karıştırılması.
