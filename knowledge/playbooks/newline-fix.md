title: Fix Windows line endings
keywords: satır sonu, crlf, windows line endings, dos2unix
1. dos2unix FILE or sed -i 's/\r$//' FILE.
2. Scripts with CRLF fail with strange errors.
Pitfalls: binary files.
