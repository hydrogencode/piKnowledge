title: Measure light levels
keywords: ışık sensörü, ldr, bh1750, ışık şiddeti, lux
1. BH1750 gives lux over I2C; an LDR needs an ADC or a capacitor timing trick.
2. Use it to switch lights or log daylight.
Pitfalls: LDR directly on a digital pin gives only on/off.
