source: 3d537bc0545d
title: ブザーとビープ音
keywords: buzzer, bip, beep, alarm sesi, piezo, ses çıkar
1. gpiozeroまたは一致するPythonライブラリを使用します（最初にapt python3-NAME）; ピンはBCM GPIO番号です。
2. アクティブブザーはBuzzer(PIN).on()でビープ音を鳴らし、パッシブブザーにはトーンが必要です: TonalBuzzer(PIN).play('A4')。
3. 音の大きいブザーにはトランジスタを使用してください。
4. ビープ音は短く保ちます。長いトーンは不快です。
Pitfalls: パッシブブザーはon()では音が出ません。
