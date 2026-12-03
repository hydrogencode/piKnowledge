title: Back up a database
keywords: veritabanı yedeği, database backup, db yedek
1. SQLite: sqlite3 db '.backup copy.db'; MariaDB: mysqldump; PostgreSQL: pg_dump.
2. Keep dated copies off the Pi; test restores.
Pitfalls: copying live database files.
