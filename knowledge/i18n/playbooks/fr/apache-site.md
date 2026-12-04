source: 371c6ed54dac
title: Héberger un site avec Apache
keywords: apache, apache2, httpd, php site, lamp
1. Installez avec sudo apt install apache2; la racine par défaut est /var/www/html.
2. Activez les sites avec a2ensite et les modules avec a2enmod, puis sudo systemctl reload apache2.
3. Testez la configuration avec sudo apache2ctl configtest.
4. Pour PHP, ajoutez les paquets libapache2-mod-php et php.
Pièges: nginx et apache essayant tous deux d'utiliser le port 80.
