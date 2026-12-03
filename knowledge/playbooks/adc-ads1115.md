title: Precise analog readings with ADS1115
keywords: ads1115, analog okuma, adc i2c, voltaj ölç
1. Connect over I2C (address 0x48); use an ADS1115 library.
2. Pick the gain for the expected voltage range.
3. Never exceed the supply voltage on inputs.
Pitfalls: overvoltage on inputs.
