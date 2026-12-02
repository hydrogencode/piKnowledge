source: f05094a26a76
title: GPIO, LEDs, Tasten und Sensoren auf einem Raspberry Pi
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. Verwende die Bibliothek gpiozero (python3-gpiozero) für LEDs, Tasten, Motoren und Servos; sie handhabt Pins sicher. Pin-Nummern sind BCM-GPIO-Nummern, nicht physische Pin-Nummern.
2. LED: from gpiozero import LED; led = LED(17); led.on(). Taste: Button(2).when_pressed = function.
3. I2C- und SPI-Geräte benötigen die aktivierte Schnittstelle (raspi-config nonint do_i2c 0, do_spi 0); liste I2C-Geräte mit i2cdetect -y 1 auf.
4. Schließe niemals einen Motor oder eine Relaisspule direkt an einen GPIO-Pin an; verwende eine Treiberplatine und speise niemals 5 V in einen GPIO-Pin ein (sie sind für 3,3 V ausgelegt).
5. Frage den Benutzer, welchen Pin er verkabelt hat, wenn dies nicht angegeben ist; rate nicht und schalte nicht wahllos Pins.
6. Teste zuerst mit einem kurzen Skript und mache es dann zu einem Dienst, wenn es ständig laufen muss.
Fallstricke: Berechtigungsfehler (der Benutzer muss in der Gruppe gpio sein); Pins, die bereits von einem anderen Programm verwendet werden; falsches Nummerierungsschema.
