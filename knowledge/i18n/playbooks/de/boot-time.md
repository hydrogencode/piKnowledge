source: a4d86cf44c29
title: Finden Sie heraus, warum der Bootvorgang langsam ist
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. Gesamtzeit: systemd-analyze; langsamste Einheiten: systemd-analyze blame | head -20.
2. Kette der Wartezeiten: systemd-analyze critical-chain.
3. Häufige Ursachen: Warten auf das Netzwerk (NetworkManager-wait-online), fehlgeschlagene Mounts, langsame SD-Karten.
4. Deaktivieren Sie Dienste, die der Benutzer nicht benötigt, mit sudo systemctl disable NAME, nachdem Sie überprüft haben, was sie tun.
Fallstricke: Deaktivieren von Diensten, die der Desktop oder der Agent benötigt.
