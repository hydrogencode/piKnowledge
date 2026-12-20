source: a4d86cf44c29
title: Açılışın neden yavaş olduğunu öğrenin
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. Toplam süre: systemd-analyze; en yavaş birimler: systemd-analyze blame | head -20.
2. Bekleme zinciri: systemd-analyze critical-chain.
3. Yaygın nedenler: ağ beklemesi (NetworkManager-wait-online), başarısız bağlamalar, yavaş SD kartlar.
4. Ne işe yaradıklarını kontrol ettikten sonra, kullanıcının ihtiyaç duymadığı servisleri sudo systemctl disable NAME komutuyla devre dışı bırakın.
Tuzaklar: masaüstünün veya ajanın ihtiyaç duyduğu servisleri devre dışı bırakmak.
