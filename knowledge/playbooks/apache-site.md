title: Serve a site with Apache
keywords: apache, apache2, httpd, php site, lamp
1. Install with sudo apt install apache2; the default root is /var/www/html.
2. Enable sites with a2ensite and modules with a2enmod, then sudo systemctl reload apache2.
3. Test the configuration with sudo apache2ctl configtest.
4. For PHP add the libapache2-mod-php and php packages.
Pitfalls: nginx and apache both trying to use port 80.
