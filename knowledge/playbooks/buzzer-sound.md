title: Buzzers and beeps
keywords: buzzer, bip, beep, alarm sesi, piezo, ses çıkar
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Active buzzers beep with Buzzer(PIN).on(); passive buzzers need a tone: TonalBuzzer(PIN).play('A4').
3. Use a transistor for loud buzzers.
4. Keep beeps short; long tones are annoying.
Pitfalls: passive buzzer silent with on().
