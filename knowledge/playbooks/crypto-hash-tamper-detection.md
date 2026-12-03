title: Use cryptographic hashes to detect data tampering
keywords: crypto hash tamper detection, kucuk degisiklik buyuk fark, veri butunluk kontrolu
1. Compute a cryptographic hash of the original data.
2. Store or share that hash alongside the data for later verification.
3. Recompute the hash later and compare it to the stored value.
4. Treat any mismatch as evidence the data has been altered since the hash was computed.
Pitfalls: relying on a weak or outdated hash algorithm for tamper detection can undermine the whole point, since some older algorithms have known ways to produce a matching hash for altered data.
