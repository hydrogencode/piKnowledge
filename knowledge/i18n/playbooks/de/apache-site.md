source: 371c6ed54dac
title: Eine Website mit Apache bereitstellen
keywords: apache, apache2, httpd, php site, lamp
1. Installieren mit sudo apt install apache2; das Standard-Rootverzeichnis ist /var/www/html.
2. Websites mit a2ensite und Module mit a2enmod aktivieren, dann sudo systemctl reload apache2.
3. Die Konfiguration mit sudo apache2ctl configtest testen.
4. Für PHP die Pakete libapache2-mod-php und php hinzufügen.
Pitfalls: nginx und apache versuchen beide, Port 80 zu verwenden.
