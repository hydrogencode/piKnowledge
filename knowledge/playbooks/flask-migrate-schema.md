title: Manage database schema changes with Flask-Migrate
keywords: flask migrate kullanimi, veritabani sema degisikligi, alembic flask, migration olusturma
1. Install Flask-Migrate and initialize it alongside Flask-SQLAlchemy in the app.
2. Run the init command once to set up the migrations folder.
3. After changing a model, generate a migration script that captures the schema difference.
4. Apply the migration to update the actual database schema to match the models.
Pitfalls: editing a model without generating and applying a matching migration leaves the database schema out of sync.
