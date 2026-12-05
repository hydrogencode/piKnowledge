source: 95f0b5a4f1f8
title: Defekte Pakete reparieren
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. Führen Sie sudo dpkg --configure -a und dann sudo apt-get -f install aus.
2. Lesen Sie die genauen Paketnamen in der Fehlermeldung; dort werden zurückgehaltene oder in Konflikt stehende Pakete angezeigt.
3. Geben Sie Speicherplatz frei, falls Schreibvorgänge fehlschlagen.
4. Vermeiden Sie das Mischen von Paketen aus anderen Distributionen.
Fallen: Hinzufügen von Ubuntu PPAs zu Raspberry Pi OS.
