source: f05094a26a76
title: GPIO, LEDs, botones y sensores en una Raspberry Pi
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. Usa la librería gpiozero (python3-gpiozero) para LEDs, botones, motores y servos; maneja los pines de forma segura. Los números de pin son números BCM GPIO, no números de pin físicos.
2. LED: from gpiozero import LED; led = LED(17); led.on(). Botón: Button(2).when_pressed = function.
3. Los dispositivos I2C y SPI necesitan que la interfaz esté activada (raspi-config nonint do_i2c 0, do_spi 0); lista los dispositivos I2C con i2cdetect -y 1.
4. Nunca conectes un motor o una bobina de relé directamente a un pin GPIO; usa una placa controladora, y nunca alimentes con 5 V un pin GPIO (son de 3.3 V).
5. Pregunta al usuario qué pin conectó cuando no se indique; no adivines ni cambies pines al azar.
6. Prueba primero con un script corto, luego conviértelo en un servicio si debe ejecutarse todo el tiempo.
Dificultades: errores de permisos (el usuario debe estar en el grupo gpio); pines ya usados por otro programa; esquema de numeración incorrecto.
