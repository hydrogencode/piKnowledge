title: Run a PHP site
keywords: php, php site, wordpress, php uygulama, lamp, lemp
1. Install php-fpm and use it with nginx (fastcgi to the php-fpm socket) or install libapache2-mod-php for Apache.
2. Check the PHP version with php -v; extensions are packages named php-NAME (php-sqlite3, php-mbstring).
3. Put a test page that prints phpinfo only for testing and delete it afterwards.
4. For WordPress add MariaDB, create a database and a user with a strong password the user chooses.
Pitfalls: leaving phpinfo pages public; wrong socket path in nginx.
