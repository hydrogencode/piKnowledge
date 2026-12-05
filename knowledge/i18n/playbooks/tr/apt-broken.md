source: 95f0b5a4f1f8
title: Bozuk paketleri düzeltme
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. sudo dpkg --configure -a komutunu, ardından sudo apt-get -f install komutunu çalıştırın.
2. Hatadaki tam paket adlarını okuyun; tutulan veya çakışan paketler orada görünür.
3. Yazma işlemleri başarısız olursa disk alanını boşaltın.
4. Diğer dağıtımlardan paketleri karıştırmaktan kaçının.
Tuzaklar: Raspberry Pi OS'e Ubuntu PPA'ları eklemek.
