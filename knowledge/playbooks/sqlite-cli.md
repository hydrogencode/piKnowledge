title: Explore an SQLite database
keywords: sqlite komut, sqlite3 cli, tablo görüntüle, sql sorgu, database explore
1. Open with sqlite3 file.db; .tables lists tables and .schema NAME shows structure.
2. Use .mode column and .headers on for readable output.
3. Export with .mode csv and .output file.csv.
4. Copy the database before running UPDATE or DELETE.
Pitfalls: changing data without a backup.
