title: Keep secrets out of shared places
keywords: gizli bilgi, secret, şifre dosyada, credentials, env güvenliği
1. Store secrets in files with mode 600 owned by the program's user.
2. Never write them into logs, screenshots, git or chat.
3. Rotate a secret when it may have leaked.
Pitfalls: secrets in command lines visible in ps.
