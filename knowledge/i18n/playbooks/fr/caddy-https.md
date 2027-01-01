source: 59c80d4d7e31
title: HTTPS automatique avec Caddy
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. Installez Caddy à partir des paquets Debian ; sa configuration est le Caddyfile.
2. Un bloc avec le nom de domaine du site et reverse_proxy vers le port local obtient automatiquement un certificat.
3. Le domaine doit pointer vers l'adresse publique du routeur et les ports 80 et 443 doivent être redirigés vers le Pi.
4. Vérifiez les journaux avec journalctl -u caddy si le certificat échoue.
Pièges : Les connexions internet CGNAT ne peuvent pas recevoir de connexions entrantes ; DNS pas encore mis à jour.
