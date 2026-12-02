source: f05094a26a76
title: GPIO, LED, boutons et capteurs sur un Raspberry Pi
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. Utilisez la bibliothèque gpiozero (python3-gpiozero) pour les LED, boutons, moteurs et servos ; elle gère les broches en toute sécurité. Les numéros de broches sont des numéros BCM GPIO, pas des numéros de broches physiques.
2. LED : from gpiozero import LED; led = LED(17); led.on(). Bouton : Button(2).when_pressed = fonction.
3. Les périphériques I2C et SPI nécessitent l'activation de l'interface (raspi-config nonint do_i2c 0, do_spi 0) ; listez les périphériques I2C avec i2cdetect -y 1.
4. Ne connectez jamais un moteur ou une bobine de relais directement à une broche GPIO ; utilisez une carte pilote, et n'envoyez jamais de 5 V dans une broche GPIO (elles sont en 3,3 V).
5. Demandez à l'utilisateur quelle broche il a câblée lorsqu'elle n'est pas indiquée ; ne devinez pas et ne changez pas de broches au hasard.
6. Testez d'abord avec un script court, puis transformez-le en service s'il doit fonctionner en permanence.
Pièges : erreurs de permission (l'utilisateur doit être dans le groupe gpio) ; broches déjà utilisées par un autre programme ; mauvais schéma de numérotation.
