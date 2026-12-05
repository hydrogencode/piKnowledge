source: a1ee17699ce4
title: Raspberry PiからArduinoをプログラムして通信する
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. arduino-cli (公式ARM64ビルド) をインストールし、arduino-cli core install arduino:avr を実行します。
2. arduino-cli board list でボードを検索します。
3. コンパイルとアップロード: arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR および arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR を実行します。
4. CH340チップ搭載のクローンは /dev/ttyUSB0 として認識されます。古いNanoブートローダーには arduino:avr:nano:cpu=atmega328old が必要です。
5. その後、pyserial を介して通信します。
Pitfalls: シリアルモニターが開いていることによるポートの競合、またはボード名の誤り。
