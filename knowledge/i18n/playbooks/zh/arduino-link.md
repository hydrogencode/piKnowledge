source: a1ee17699ce4
title: 在树莓派上对 Arduino 进行编程和通信
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. 安装 arduino-cli (官方 ARM64 版本) 并运行 arduino-cli core install arduino:avr。
2. 使用 arduino-cli board list 查找开发板。
3. 编译并上传：arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR 和 arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR。
4. 使用 CH340 芯片的克隆版会显示为 /dev/ttyUSB0；旧版 Nano 引导加载程序需要 arduino:avr:nano:cpu=atmega328old。
5. 之后通过 pyserial 与其通信。
Pitfalls: 端口被占用（因为串口监视器已打开）；开发板名称错误。
