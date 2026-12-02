source: aac3b8324a6c
title: Küçük bir web uygulaması (Flask) oluşturun ve çalıştırın
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. Yükleyin: sudo apt-get install -y python3-flask (veya pip install flask ile bir venv kullanın).
2. Uygulamayı kendi klasörüne yerleştirin: app.py, HTML için templates/, CSS ve JS için static/.
3. Diğer cihazların erişmesi gerektiğinde tüm arayüzlerde çalıştırın: app.run(host tüm arayüzlere ayarlı, port 5000). Uzun süre çalışacak şeyler için debug modunu kapalı tutun.
4. Tarayıcı olmadan test edin: app.test_client().get('/') içeren python3 -c kullanın ve status_code 200 ile metni kontrol edin.
5. Ardından masaüstü kullanıcı olarak Chromium'da açın ve sayfanın düzgün göründüğünü kontrol etmek için bir ekran görüntüsü alın.
6. Görevden sonra çalışmaya devam etmesini sağlayın: WorkingDirectory ve Restart=on-failure içeren bir systemd servisi kullanın.
7. Çok sayıda kayıt olduğunda, verileri bir metin dosyası yerine SQLite'ta (sqlite3 modülü) depolayın.
Tuzaklar: portun zaten kullanımda olması (ss -ltnp ile bulun); şablon bulunamadı (yanlış klasör adı); kod değişikliklerinden sonra yeniden başlatmayı unutmak.
