source: 0171a2a4d4be
title: Oturum açıldıktan sonra bir programı otomatik başlat
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. GUI programları: .config içindeki kullanıcının autostart klasöründe bir .desktop dosyası.
2. Arka plan programları: bunun yerine bir systemd servisi.
3. Oturumu kapatıp açarak veya yeniden başlatarak test edin (önce kullanıcıya sorun).
Tuzaklar: GUI uygulamalarını root servislerine koymak.
