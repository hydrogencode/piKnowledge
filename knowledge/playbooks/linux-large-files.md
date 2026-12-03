title: Find the biggest files
keywords: büyük dosyalar, yer kaplayan, en büyük dosya
1. find / -xdev -type f -size +500M 2>/dev/null; or ncdu for folders.
Pitfalls: deleting system files.
