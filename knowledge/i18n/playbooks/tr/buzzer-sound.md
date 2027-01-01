source: 3d537bc0545d
başlık: Buzzerlar ve bip sesleri
keywords: buzzer, bip, beep, alarm sesi, piezo, ses çıkar
1. gpiozero veya eşleşen Python kütüphanesini kullanın (önce apt python3-NAME); pinler BCM GPIO numaralarıdır.
2. Aktif buzzerlar Buzzer(PIN).on() ile bip sesi çıkarır; pasif buzzerlar için bir tona ihtiyaç vardır: TonalBuzzer(PIN).play('A4').
3. Yüksek sesli buzzerlar için bir transistör kullanın.
4. Bip seslerini kısa tutun; uzun tonlar rahatsız edicidir.
Tuzaklar: pasif buzzer on() ile sessiz kalır.
