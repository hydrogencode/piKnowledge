title: MariaDB or MySQL database
keywords: mysql, mariadb, veritabanı, database, sql server, db kur
1. Install with sudo apt install mariadb-server and run sudo mysql_secure_installation.
2. Create a database and a user with only the rights it needs; avoid using root for apps.
3. Connect with sudo mysql locally; apps use the user and password from their config.
4. Back up with mysqldump into a dated file.
Pitfalls: apps using the root account; databases on a failing SD card without backups.
