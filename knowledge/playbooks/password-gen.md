title: Generate strong passwords
keywords: şifre üret, password generator, güçlü şifre, random password
1. Use Python's secrets module (not random) or pwgen.
2. Long passphrases of random words are strong and easy to type.
3. Show the password once to the user; do not store it in logs or files unless asked.
Pitfalls: using random instead of secrets.
