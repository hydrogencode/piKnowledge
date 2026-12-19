source: 64a3a1a4b44b
titre: Le périphérique Bluetooth ne veut pas s'appairer ou se connecter
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. Redémarrez le service : sudo systemctl restart bluetooth ; vérifiez rfkill list.
2. Dans bluetoothctl : faites remove ADDRESS, puis scan on, pair, trust, connect avec le périphérique en mode appairage.
3. Les périphériques audio nécessitent que PipeWire soit en cours d'exécution dans la session utilisateur.
4. Le Wi-Fi et le Bluetooth partagent l'antenne ; un Wi-Fi intensif peut perturber l'audio.
Pièges : périphérique appairé à un autre téléphone.
