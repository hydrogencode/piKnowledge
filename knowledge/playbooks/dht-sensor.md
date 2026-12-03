title: Temperature and humidity with DHT11 or DHT22
keywords: dht11, dht22, nem, humidity, sıcaklık sensörü, temperature sensor, am2302
1. Connect VCC to 3.3 V, GND, and DATA to a GPIO pin (a 10k pull-up if the module has none).
2. Use the adafruit-circuitpython-dht library in a venv (needs libgpiod) or the dht11 overlay: dtoverlay=dht11,gpiopin=4 then read /sys/bus/iio/devices.
3. Read no more often than every 2 seconds; DHT sensors often fail single reads, so retry.
4. Log readings with a timestamp to CSV for charts.
Pitfalls: reading too fast; expecting precise values from a DHT11.
