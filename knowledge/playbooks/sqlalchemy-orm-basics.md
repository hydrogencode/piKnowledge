title: Work with databases as Python objects using SQLAlchemy
keywords: sqlalchemy orm, python veritabani nesnesi, sqlalchemy model tanimlama, orm temelleri
1. Define a model class for each table, mapping columns to typed attributes.
2. Create an engine pointing at the database and a session to manage transactions.
3. Query, add and update rows through the session instead of writing raw SQL strings.
4. Commit the session to save changes, or roll it back to discard them.
Pitfalls: forgetting to commit a session leaves changes only in memory, never written to the database.
