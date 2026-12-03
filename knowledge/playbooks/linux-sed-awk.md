title: Edit text with sed and awk
keywords: sed, awk, metin değiştir
1. sed -i.bak 's/old/new/g' file keeps a backup; awk '{print $2}' prints the second column.
Pitfalls: sed -i without a backup.
