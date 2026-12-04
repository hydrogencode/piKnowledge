source: 371c6ed54dac
title: Развертывание сайта с помощью Apache
keywords: apache, apache2, httpd, php site, lamp
1. Установите с помощью sudo apt install apache2; корневая директория по умолчанию — /var/www/html.
2. Включите сайты с помощью a2ensite и модули с помощью a2enmod, затем выполните sudo systemctl reload apache2.
3. Проверьте конфигурацию с помощью sudo apache2ctl configtest.
4. Для PHP добавьте пакеты libapache2-mod-php и php.
Pitfalls: nginx и apache одновременно пытаются использовать порт 80.
