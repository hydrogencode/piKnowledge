title: Protect an API with a key
keywords: api anahtarı koruma, token doğrulama
1. Check a header against a stored hash; return 401 if missing; rotate keys.
Pitfalls: keys in query strings showing in logs.
