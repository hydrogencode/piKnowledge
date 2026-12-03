title: Find files by name or content
keywords: dosya bul, find file, dosya ara, içinde geçen, grep -r
1. By name: find PATH -iname '*word*' 2>/dev/null.
2. By content: grep -rIl 'text' PATH.
3. Recently changed: find PATH -mmin -60.
4. Limit the search path for speed.
Pitfalls: searching all of / slowly.
