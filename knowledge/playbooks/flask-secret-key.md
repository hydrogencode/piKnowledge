title: Set a proper SECRET_KEY for a Flask app
keywords: flask secret key, oturum guvenligi, session cookie imzalama, flask config
1. Generate a long random value using Python's secrets module.
2. Set app.config['SECRET_KEY'] to that value before running the app.
3. Load the key from an environment variable in production instead of hardcoding it in source.
4. Rotate the key only when necessary, since changing it invalidates all existing sessions.
Pitfalls: a short or guessable secret key lets an attacker forge session cookies.
