title: Find the biggest files
keywords: en büyük dosyalar, büyük dosya bul
1. find PATH -xdev -type f -size +200M -printf '%s %p\n' | sort -n | tail.
Pitfalls: deleting system files.
