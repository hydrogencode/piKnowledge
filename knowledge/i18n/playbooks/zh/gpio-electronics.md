source: f05094a26a76
title: Raspberry Pi 上的 GPIO、LED、按钮和传感器
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. 使用 gpiozero 库 (python3-gpiozero) 来控制 LED、按钮、电机和舵机；它能安全地处理引脚。引脚编号为 BCM GPIO 编号，而非物理引脚编号。
2. LED: from gpiozero import LED; led = LED(17); led.on()。按钮: Button(2).when_pressed = function。
3. I2C 和 SPI 设备需要开启接口 (raspi-config nonint do_i2c 0, do_spi 0)；使用 i2cdetect -y 1 列出 I2C 设备。
4. 切勿将电机或继电器线圈直接连接到 GPIO 引脚；请使用驱动板，且切勿将 5 V 电压输入到 GPIO 引脚（它们是 3.3 V）。
5. 当用户未说明时，询问他们连接了哪个引脚；不要猜测并随意切换引脚。
6. 先用简短的脚本进行测试，如果必须一直运行，再将其设置为服务。
陷阱: 权限错误（用户必须在 gpio 组中）；引脚已被其他程序占用；编号方案错误。
