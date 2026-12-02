source: de67aa374cad
title: 组织、查找和清理文件
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. 操作前先查看：列出当前内容 (ls -la, find DIR -maxdepth 2, du -sh *) 并展示大规模更改的计划。
2. 使用简短脚本按类型或日期移动到文件夹中；先打印将要执行的操作（试运行），然后再执行。
3. 未经询问绝不删除用户文件；将可疑文件移动到名为 to-delete 的文件夹中。
4. 通过校验和 (sha256sum) 而非名称来查找重复文件。
5. 小心批量重命名：保留扩展名，避免覆盖 (mv -n)。
6. 最后总结更改内容（计数和文件夹）。
Pitfalls: 文件名中的空格；隐藏文件；覆盖同名文件。
