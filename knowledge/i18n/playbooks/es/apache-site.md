source: 371c6ed54dac
title: Servir un sitio con Apache
keywords: apache, apache2, httpd, php site, lamp
1. Instalar con sudo apt install apache2; la raíz predeterminada es /var/www/html.
2. Habilitar sitios con a2ensite y módulos con a2enmod, luego sudo systemctl reload apache2.
3. Probar la configuración con sudo apache2ctl configtest.
4. Para PHP añadir los paquetes libapache2-mod-php y php.
Pitfalls: nginx y apache intentando usar el puerto 80 simultáneamente.
