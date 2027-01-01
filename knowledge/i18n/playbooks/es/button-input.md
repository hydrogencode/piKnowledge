source: 9791708ed224
title: Leer un botón pulsador
keywords: buton, button, düğme, basınca, push button, switch, anahtar, when_pressed, gpio input
1. Use gpiozero o la biblioteca de Python correspondiente (primero apt python3-NAME); los pines son números BCM GPIO.
2. Conecte el botón entre un pin GPIO y GND; gpiozero Button(PIN) activa la resistencia pull-up interna.
3. Reaccione a las pulsaciones con button.when_pressed = function y mantenga el script activo con signal.pause().
4. Añada bounce_time=0.05 cuando una pulsación se cuente varias veces.
5. Para pulsaciones largas utilice hold_time y when_held.
Pitfalls: conectar el botón a 5 V; olvidar signal.pause por lo que el script se cierra de inmediato.
