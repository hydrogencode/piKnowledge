title: Understand how sparse files save disk space
keywords: sparse file nedir, seyrek dosya depolama, bos alan rezervasyonu disk
1. A sparse file reserves a logical size without immediately writing data for every byte.
2. Unwritten regions are tracked as holes and don't consume actual disk space until written.
3. Tools like du show the real space used, while ls -l shows the full logical size.
4. Copying a sparse file with a tool that doesn't understand holes can turn it into a full-size file.
Pitfalls: a backup or transfer tool unaware of sparse files can expand a small sparse file into one that fully occupies its logical size.
