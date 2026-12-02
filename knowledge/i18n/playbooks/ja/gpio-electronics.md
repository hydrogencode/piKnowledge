source: f05094a26a76
title: Raspberry PiにおけるGPIO、LED、ボタン、センサー
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. LED、ボタン、モーター、サーボにはgpiozeroライブラリ (python3-gpiozero) を使用してください。ピンを安全に制御できます。ピン番号は物理ピン番号ではなく、BCM GPIO番号です。
2. LED: from gpiozero import LED; led = LED(17); led.on()。ボタン: Button(2).when_pressed = function。
3. I2CおよびSPIデバイスはインターフェースを有効にする必要があります (raspi-config nonint do_i2c 0, do_spi 0)。I2Cデバイスのリスト表示には i2cdetect -y 1 を使用します。
4. モーターやリレーコイルをGPIOピンに直接接続しないでください。必ずドライバーボードを使用し、GPIOピンに5 Vを供給しないでください (GPIOは3.3 Vです)。
5. 接続先のピンが指定されていない場合はユーザーに尋ねてください。推測でランダムなピンに切り替えないでください。
6. まず短いスクリプトでテストし、常時実行する必要がある場合はサービス化してください。
Pitfalls: 権限エラー (ユーザーはgpioグループに属している必要があります)、他のプログラムが既に使用しているピン、誤った番号付けスキーム。
