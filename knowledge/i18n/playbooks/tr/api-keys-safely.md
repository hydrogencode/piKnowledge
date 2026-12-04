source: b2dfdb024db4
title: Kod içerisinde API anahtarlarını ve şifreleri yönetme
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. Gizli bilgileri ortam değişkenlerinde veya kod klasörünün dışında, 600 moduna sahip bir dosyada tutun.
2. Bunları başlangıçta yükleyin ve asla yazdırmayın; günlüklerde maskeleyin.
3. Gizli bilgiler dosyasını .gitignore dosyasına ekleyin.
4. Bir anahtar sızarsa, kullanıcı onu iptal etmeli ve yenisini oluşturmalıdır.
Pitfalls: ekran görüntülerinde, günlüklerde veya git geçmişinde kalan anahtarlar.
