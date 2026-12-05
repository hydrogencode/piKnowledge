source: 95f0b5a4f1f8
title: Reparar paquetes rotos
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. Ejecuta sudo dpkg --configure -a, luego sudo apt-get -f install.
2. Lee los nombres exactos de los paquetes en el error; allí se muestran los paquetes retenidos o en conflicto.
3. Libera espacio en disco si las escrituras fallan.
4. Evita mezclar paquetes de otras distribuciones.
Pitfalls: añadir PPAs de Ubuntu a Raspberry Pi OS.
