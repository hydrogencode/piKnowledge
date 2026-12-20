source: a4d86cf44c29
título: Averigua por qué el arranque es lento
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. Tiempo total: systemd-analyze; unidades más lentas: systemd-analyze blame | head -20.
2. Cadena de esperas: systemd-analyze critical-chain.
3. Causas comunes: espera de red (NetworkManager-wait-online), montajes fallidos, tarjetas SD lentas.
4. Deshabilita servicios que el usuario no necesite con sudo systemctl disable NAME, después de comprobar qué hacen.
Trampas: deshabilitar servicios que el escritorio o el agente necesiten.
