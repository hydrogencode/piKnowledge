source: 3d537bc0545d
título: Buzzers y pitidos
keywords: buzzer, bip, beep, alarm sesi, piezo, ses çıkar
1. Usa gpiozero o la biblioteca de Python correspondiente (primero apt python3-NAME); los pines son números BCM GPIO.
2. Los buzzers activos pitan con Buzzer(PIN).on(); los pasivos necesitan un tono: TonalBuzzer(PIN).play('A4').
3. Usa un transistor para buzzers ruidosos.
4. Mantén los pitidos cortos; los tonos largos son molestos.
Dificultades: el buzzer pasivo permanece en silencio con on().
