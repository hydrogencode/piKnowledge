source: 3d537bc0545d
title: Summer und Pieptöne
keywords: buzzer, bip, beep, alarm sesi, piezo, ses çıkar
1. Verwende gpiozero oder die passende Python-Bibliothek (zuerst apt python3-NAME); Pins sind BCM GPIO-Nummern.
2. Aktive Summer piepen mit Buzzer(PIN).on(); passive Summer benötigen einen Ton: TonalBuzzer(PIN).play('A4').
3. Verwende einen Transistor für laute Summer.
4. Halte Pieptöne kurz; lange Töne sind nervig.
Fallen: passiver Summer stumm bei on().
