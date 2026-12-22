source: a4d86cf44c29
title: 找出启动缓慢的原因
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. 总时间：systemd-analyze；最慢的服务单元：systemd-analyze blame | head -20。
2. 等待链：systemd-analyze critical-chain。
3. 常见原因：网络等待（NetworkManager-wait-online）、挂载失败、慢速 SD 卡。
4. 在检查它们的作用后，使用 sudo systemctl disable NAME 禁用用户不需要的服务。
陷阱：禁用桌面或代理需要的服务。
