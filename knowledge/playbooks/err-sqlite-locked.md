title: SQLite database is locked
keywords: database is locked, sqlite kilit
1. Close connections quickly, use WAL mode, one writer at a time; add a timeout.
Pitfalls: long open transactions.
