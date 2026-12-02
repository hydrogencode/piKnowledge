source: f05094a26a76
title: Raspberry Pi üzerinde GPIO, LED'ler, butonlar ve sensörler
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. LED'ler, butonlar, motorlar ve servolar için gpiozero kütüphanesini (python3-gpiozero) kullanın; pinleri güvenli bir şekilde yönetir. Pin numaraları fiziksel pin numaraları değil, BCM GPIO numaralarıdır.
2. LED: from gpiozero import LED; led = LED(17); led.on(). Buton: Button(2).when_pressed = function.
3. I2C ve SPI cihazları için arayüzün açılması gerekir (raspi-config nonint do_i2c 0, do_spi 0); I2C cihazlarını listelemek için i2cdetect -y 1 komutunu kullanın.
4. Bir motoru veya röle bobinini asla doğrudan bir GPIO pinine bağlamayın; bir sürücü kartı kullanın ve asla bir GPIO pinine 5 V vermeyin (bunlar 3.3 V'tur).
5. Belirtilmediğinde kullanıcıya hangi pine bağlantı yaptığını sorun; tahmin yürütmeyin ve rastgele pinleri değiştirmeyin.
6. Önce kısa bir betik ile test edin, ardından sürekli çalışması gerekiyorsa bir servis haline getirin.
Pitfalls: izin hataları (kullanıcı gpio grubunda olmalıdır); başka bir program tarafından halihazırda kullanılan pinler; yanlış numaralandırma şeması.
