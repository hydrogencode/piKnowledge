title: Switch devices with a relay
keywords: röle, relay, lamba aç, switch lamp, priz, outlet, 220v, prize bağla
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Use a relay module with a transistor and diode; many modules are active-low (LOW turns them on).
3. gpiozero OutputDevice(PIN, active_high=False) for active-low modules.
4. Mains voltage (220 V) is dangerous: tell the user to use a ready-made certified smart plug or an enclosed relay box instead of open wiring.
5. Test with a low-voltage load first.
Pitfalls: open mains wiring; 5 V relay coils driven straight from a GPIO pin.
