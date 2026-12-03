title: Encrypt files
keywords: şifrele dosya, encrypt, gpg, parola ile koru, zip şifre
1. gpg --symmetric FILE asks for a passphrase (the user types it) and makes FILE.gpg.
2. Decrypt with gpg -d FILE.gpg > FILE.
3. 7z archives with -p and AES-256 work on Windows too.
4. If the passphrase is lost the data is gone.
Pitfalls: weak zip encryption; forgetting the passphrase.
