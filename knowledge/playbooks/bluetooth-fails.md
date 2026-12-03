title: Bluetooth device will not pair or connect
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. Restart the service: sudo systemctl restart bluetooth; check rfkill list.
2. In bluetoothctl: remove ADDRESS, then scan on, pair, trust, connect with the device in pairing mode.
3. Audio devices need PipeWire running in the user session.
4. Wi-Fi and Bluetooth share the antenna; heavy Wi-Fi can disturb audio.
Pitfalls: device paired to another phone.
