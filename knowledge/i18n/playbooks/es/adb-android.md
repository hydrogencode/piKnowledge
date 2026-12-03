source: 4e42ef60385a
title: Controla un teléfono Android desde la Pi con adb
keywords: adb, android, telefon bağla, android debug, apk yükle, ekran görüntüsü telefon
1. Instala android-tools-adb; el usuario habilita la depuración USB en el teléfono y acepta la solicitud.
2. Comprueba con adb devices; instala aplicaciones con adb install app.apk.
3. Captura de pantalla: adb exec-out screencap -p > phone.png.
4. Controla únicamente teléfonos que sean propiedad del usuario.
Pitfalls: dispositivo no autorizado hasta que se acepte la solicitud en el teléfono.
