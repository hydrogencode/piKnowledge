source: 4e42ef60385a
title: Управление Android-телефоном с Pi с помощью adb
keywords: adb, android, telefon bağla, android debug, apk yükle, ekran görüntüsü telefon
1. Установите android-tools-adb; пользователь включает отладку по USB на телефоне и принимает запрос.
2. Проверьте с помощью adb devices; устанавливайте приложения с помощью adb install app.apk.
3. Скриншот: adb exec-out screencap -p > phone.png.
4. Управляйте только телефонами, которые принадлежат пользователю.
Pitfalls: неавторизованное устройство, пока запрос не будет принят на телефоне.
