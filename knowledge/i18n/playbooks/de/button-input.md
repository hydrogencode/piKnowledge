source: 9791708ed224
title: Read a push button
keywords: buton, button, düğme, basınca, push button, switch, anahtar, when_pressed, gpio input
1. Verwenden Sie gpiozero oder die passende Python-Bibliothek (zuerst apt python3-NAME); Pins sind BCM GPIO-Nummern.
2. Verdrahten Sie den Taster zwischen einem GPIO-Pin und GND; gpiozero Button(PIN) schaltet den internen Pull-up-Widerstand ein.
3. Reagieren Sie auf Tastendrücke mit button.when_pressed = function und halten Sie das Skript mit signal.pause() am Leben.
4. Fügen Sie bounce_time=0.05 hinzu, wenn ein Tastendruck mehrfach gezählt wird.
5. Verwenden Sie für lange Tastendrücke hold_time und when_held.
Pitfalls: Verdrahtung des Tasters mit 5 V; Vergessen von signal.pause, sodass das Skript sofort beendet wird.
