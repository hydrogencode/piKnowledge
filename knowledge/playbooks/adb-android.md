title: Control an Android phone from the Pi with adb
keywords: adb, android, telefon bağla, android debug, apk yükle, ekran görüntüsü telefon
1. Install android-tools-adb; the user enables USB debugging on the phone and accepts the prompt.
2. Check with adb devices; install apps with adb install app.apk.
3. Screenshot: adb exec-out screencap -p > phone.png.
4. Only control phones the user owns.
Pitfalls: unauthorized device until the prompt is accepted on the phone.
