source: 4e42ef60385a
title: Pi üzerinden adb ile bir Android telefon kontrol et
keywords: adb, android, telefon bağla, android debug, apk yükle, ekran görüntüsü telefon
1. android-tools-adb'yi kurun; kullanıcı telefonda USB hata ayıklamayı etkinleştirir ve istemi kabul eder.
2. adb devices ile kontrol edin; uygulamaları adb install app.apk ile yükleyin.
3. Ekran görüntüsü: adb exec-out screencap -p > phone.png.
4. Yalnızca kullanıcının sahip olduğu telefonları kontrol edin.
Pitfalls: telefonda istem kabul edilene kadar yetkisiz cihaz.
