source: 64a3a1a4b44b
title: 蓝牙设备无法配对或连接
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. 重启服务：sudo systemctl restart bluetooth；检查 rfkill list。
2. 在 bluetoothctl 中：输入 remove ADDRESS，然后输入 scan on、pair、trust，并在设备处于配对模式时进行 connect。
3. 音频设备需要在用户会话中运行 PipeWire。
4. Wi-Fi 和蓝牙共用天线；大量的 Wi-Fi 活动可能会干扰音频。
Pitfalls: 设备已与另一台手机配对。
