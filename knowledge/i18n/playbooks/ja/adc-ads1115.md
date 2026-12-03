source: bb630c39421a
title: ADS1115による高精度アナログ読み取り
keywords: ads1115, analog okuma, adc i2c, voltaj ölç
1. I2C経由で接続し（アドレス 0x48）、ADS1115ライブラリを使用します。
2. 予想される電圧範囲に合わせてゲインを選択します。
3. 入力電圧が供給電圧を超えないようにしてください。
Pitfalls: 入力への過電圧。
