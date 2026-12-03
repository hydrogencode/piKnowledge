title: Fix Turkish character problems
keywords: türkçe karakter, ş ğ ı bozuk, türkçe klavye
1. Use UTF-8 everywhere: locale, files, terminal.
2. Convert old files with iconv -f windows-1254 -t utf-8.
3. Turkish dotted and dotless i: use locale-aware case functions or casefold carefully.
Pitfalls: lower() of I giving i in Turkish text.
