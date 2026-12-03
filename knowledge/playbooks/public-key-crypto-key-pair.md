title: Understand the linked key pair in public key cryptography
keywords: public key crypto key pair, acik ozel anahtar, simetrik sifreleme farki
1. Generate a linked public and private key pair using an appropriate algorithm.
2. Share the public key freely, since it alone can't be used to decrypt data.
3. Keep the private key secret, since it's needed to decrypt what was encrypted with the public key.
4. Understand why this solves a key distribution problem symmetric encryption handles less easily.
Pitfalls: confusing which key does what, like accidentally sharing the private key, defeats the entire security model this system depends on.
