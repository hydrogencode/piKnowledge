source: 4e42ef60385a
title: Contrôler un téléphone Android depuis le Pi avec adb
keywords: adb, android, telefon bağla, android debug, apk yükle, ekran görüntüsü telefon
1. Installer android-tools-adb ; l'utilisateur active le débogage USB sur le téléphone et accepte l'invite.
2. Vérifier avec adb devices ; installer des applications avec adb install app.apk.
3. Capture d'écran : adb exec-out screencap -p > phone.png.
4. Ne contrôler que les téléphones appartenant à l'utilisateur.
Pièges : appareil non autorisé tant que l'invite n'est pas acceptée sur le téléphone.
