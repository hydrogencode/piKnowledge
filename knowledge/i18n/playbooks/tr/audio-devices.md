source: 05e32aeb9b53
title: Ses çıkışı, ses seviyesi ve Bluetooth ses
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. wpctl status (PipeWire, yeni Pi OS) veya aplay -l ile çıkışları listeleyin; wpctl set-default ID ile varsayılan çıkışı ayarlayın.
2. Ses seviyesi: wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) veya amixer set Master 70%.
3. Sesi test edin: speaker-test -t wav -c 2 -l 1 veya ffplay -nodisp -autoexit file.mp3 ile bir dosya oynatın.
4. Bluetooth hoparlör: bluetoothctl, ardından scan on, pair ADDRESS, connect ADDRESS, trust ADDRESS; önce hoparlörü eşleştirme moduna alın.
5. Mikrofondan kayıt: arecord -d 5 -f cd test.wav, ardından kontrol etmek için geri oynatın.
6. Ses komutlarını masaüstü kullanıcısı olarak çalıştırın; ses sunucusu root'a değil, kullanıcı oturumuna aittir.
Pitfalls: Sesin jak yerine HDMI'a gitmesi; root'un kullanıcının PipeWire'ına erişememesi; Bluetooth cihazının güvenilir olmaması nedeniyle yeniden bağlanmaması.
