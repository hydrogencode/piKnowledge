source: 3d537bc0545d
titre: Buzzers et bips
keywords: buzzer, bip, beep, alarm sesi, piezo, ses çıkar
1. Utilisez gpiozero ou la bibliothèque Python correspondante (apt python3-NAME d'abord) ; les broches sont des numéros BCM GPIO.
2. Les buzzers actifs émettent un bip avec Buzzer(PIN).on() ; les buzzers passifs nécessitent une tonalité : TonalBuzzer(PIN).play('A4').
3. Utilisez un transistor pour les buzzers bruyants.
4. Gardez les bips courts ; les tonalités longues sont agaçantes.
Pièges : buzzer passif silencieux avec on().
