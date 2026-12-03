source: bb630c39421a
title: 使用 ADS1115 进行精准模拟读数
keywords: ads1115, analog okuma, adc i2c, voltaj ölç
1. 通过 I2C 连接（地址 0x48）；使用 ADS1115 库。
2. 针对预期电压范围选择增益。
3. 输入端电压切勿超过供电电压。
Pitfalls: 输入端过压。
