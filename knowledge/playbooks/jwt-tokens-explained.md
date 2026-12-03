title: Understand what a JWT actually protects
keywords: jwt nedir, token imzalama, jwt guvenlik notu, payload sifreleme degil
1. A JWT consists of a header, payload and signature, each encoded and joined with dots.
2. The signature proves the token wasn't tampered with, but the payload itself is readable by anyone.
3. Never put secret information directly in a JWT payload, since it isn't encrypted by default.
4. Set a reasonable expiration time on tokens so a leaked one isn't valid indefinitely.
Pitfalls: treating a JWT's contents as confidential is a common mistake, since anyone can decode and read the payload without the signing key.
