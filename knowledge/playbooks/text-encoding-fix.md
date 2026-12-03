title: Fix broken text encoding
keywords: bozuk türkçe karakter, encoding, iconv, utf-8 çevir
1. Detect with file -i; convert with iconv -f WINDOWS-1254 -t UTF-8 in > out.
2. Check a few lines after converting.
Pitfalls: double conversion.
