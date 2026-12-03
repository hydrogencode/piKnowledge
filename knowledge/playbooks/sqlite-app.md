title: Use SQLite for app data
keywords: sqlite, sqlite3, küçük veritabanı, local database, db dosyası
1. SQLite needs no server: Python's sqlite3 module and the sqlite3 command-line tool work on a single file.
2. Create tables with explicit types and an id column; use parameterized queries (question marks), never string formatting.
3. Turn on WAL mode (PRAGMA journal_mode=WAL) when several processes read and write.
4. Back up with the .backup command or by copying the file while nothing writes.
Pitfalls: building SQL with string formatting; copying the file during writes.
