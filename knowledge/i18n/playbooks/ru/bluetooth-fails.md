source: 64a3a1a4b44b
title: Bluetooth-устройство не сопрягается или не подключается
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. Перезапустите службу: sudo systemctl restart bluetooth; проверьте rfkill list.
2. В bluetoothctl: выполните remove ADDRESS, затем scan on, pair, trust, connect с устройством в режиме сопряжения.
3. Для аудиоустройств требуется запущенный PipeWire в сеансе пользователя.
4. Wi-Fi и Bluetooth используют общую антенну; высокая нагрузка на Wi-Fi может мешать работе аудио.
Pitfalls: устройство сопряжено с другим телефоном.
