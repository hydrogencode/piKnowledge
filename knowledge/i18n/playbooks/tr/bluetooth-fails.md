source: 64a3a1a4b44b
title: Bluetooth cihazı eşleşmiyor veya bağlanmıyor
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. Servisi yeniden başlatın: sudo systemctl restart bluetooth; rfkill list komutunu kontrol edin.
2. bluetoothctl içinde: remove ADDRESS komutunu kullanın, ardından cihazı eşleşme moduna alarak scan on, pair, trust, connect işlemlerini yapın.
3. Ses cihazları için kullanıcı oturumunda PipeWire çalışıyor olmalıdır.
4. Wi-Fi ve Bluetooth aynı anteni paylaşır; yoğun Wi-Fi kullanımı sesi bozabilir.
Pitfalls: cihaz başka bir telefona eşleşmiş olabilir.
