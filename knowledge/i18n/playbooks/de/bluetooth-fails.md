source: 64a3a1a4b44b
title: Bluetooth-Gerät lässt sich nicht koppeln oder verbinden
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. Starten Sie den Dienst neu: sudo systemctl restart bluetooth; prüfen Sie rfkill list.
2. In bluetoothctl: remove ADDRESS, dann scan on, pair, trust, connect mit dem Gerät im Kopplungsmodus.
3. Audiogeräte benötigen PipeWire, das in der Benutzersitzung läuft.
4. Wi-Fi und Bluetooth teilen sich die Antenne; starkes Wi-Fi kann die Audioqualität stören.
Pitfalls: Gerät ist mit einem anderen Telefon gekoppelt.
