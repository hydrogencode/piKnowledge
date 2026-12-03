title: GPIO pin is busy
keywords: gpio busy, pin kullanımda, device or resource busy gpio, gpio hata
1. Another program or a device tree overlay uses the pin.
2. Stop old scripts (pgrep -af python) and check enabled interfaces.
3. Choose a free pin.
Pitfalls: two scripts controlling the same pin.
