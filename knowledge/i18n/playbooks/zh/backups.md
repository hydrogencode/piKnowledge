source: 49d00160f299
title: 备份文件并整理旧备份
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. 使用 rsync -a --delete SOURCE/ DEST/ 进行镜像，或者创建带日期的归档：tar czf backup-$(date +%F).tar.gz FOLDER。
2. 将备份存储在另一块磁盘或另一台计算机上；存储在同一张 SD 卡上的备份会随卡一同丢失。
3. 使用 find DEST -name 'backup-*.tar.gz' -mtime +7 -delete 按时间删除旧归档（先在不带 -delete 的情况下检查 find 命令）。
4. 使用 systemd 定时器每晚运行（参见定时任务指南）。
5. 测试一次恢复：将一个归档解压到临时文件夹并比较几个文件。
Pitfalls: rsync 中缺少尾部斜杠会将文件夹复制到其自身内部；磁盘空间填满；将备份文件夹备份到其自身内部。
