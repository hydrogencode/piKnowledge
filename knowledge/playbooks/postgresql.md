title: PostgreSQL database
keywords: postgresql, postgres, psql, veritabanı, relational database
1. Install with sudo apt install postgresql; manage it as the postgres user: sudo -u postgres psql.
2. Create a role and a database for the app; give it a password for network connections.
3. Local connections use peer authentication by default.
4. Back up with pg_dump.
Pitfalls: memory use on small Pis; listening on all interfaces without need.
