source: 95f0b5a4f1f8
title: 修复损坏的软件包
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. 运行 sudo dpkg --configure -a，然后运行 sudo apt-get -f install。
2. 读取错误中确切的软件包名称；保留或冲突的软件包会显示在那里。
3. 如果写入失败，请释放磁盘空间。
4. 避免混合使用来自其他发行版的软件包。
陷阱：将 Ubuntu PPA 添加到 Raspberry Pi OS。
