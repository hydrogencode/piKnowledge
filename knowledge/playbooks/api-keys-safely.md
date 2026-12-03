title: Handle API keys and passwords in code
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. Keep secrets in environment variables or a file with mode 600, outside the code folder.
2. Load them at start and never print them; mask them in logs.
3. Add the secrets file to .gitignore.
4. If a key leaks, the user should revoke it and create a new one.
Pitfalls: keys in screenshots, logs or git history.
