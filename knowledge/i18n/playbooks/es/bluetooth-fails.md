source: 64a3a1a4b44b
título: El dispositivo Bluetooth no se empareja ni se conecta
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. Reinicie el servicio: sudo systemctl restart bluetooth; verifique rfkill list.
2. En bluetoothctl: ejecute remove ADDRESS, luego scan on, pair, trust, connect con el dispositivo en modo de emparejamiento.
3. Los dispositivos de audio necesitan PipeWire ejecutándose en la sesión del usuario.
4. El Wi-Fi y el Bluetooth comparten la antena; un uso intensivo de Wi-Fi puede interferir con el audio.
Dificultades: dispositivo emparejado con otro teléfono.
