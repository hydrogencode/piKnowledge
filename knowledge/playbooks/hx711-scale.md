title: Weight scale with load cell and HX711
keywords: hx711, load cell, terazi, ağırlık, weight, scale, tartı
1. Wire the load cell to the HX711 and HX711 DT and SCK to two GPIO pins.
2. Use an HX711 Python library; tare with no load, then calibrate with a known weight.
3. Average many readings; mechanical mounting matters more than code.
Pitfalls: load cell wires in the wrong order; vibration.
