title: Connect a game controller
keywords: oyun kolu, gamepad, joystick, controller, ps4 kol, xbox kol
1. USB controllers work at once; Bluetooth ones pair with bluetoothctl (pairing mode on the controller).
2. Test with jstest /dev/input/js0 (package joystick) or evtest.
3. Map buttons in the game's settings.
Pitfalls: controller not trusted, so it does not reconnect.
