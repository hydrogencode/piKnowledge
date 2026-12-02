source: 1f434370b523
title: 在树莓派上运行 Minecraft Java 服务器
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. 安装 Java 21: sudo apt-get install -y openjdk-21-jre-headless; 使用 java -version 检查。
2. 创建一个文件夹（例如 ~/mcserver）并从官方 Paper 下载页面（或官方原版服务器 jar）获取服务器 jar 文件。使用 file NAME 检查文件；它必须是 Java 存档，而不是 HTML。
3. 首次启动: java -Xms1G -Xmx2G -jar server.jar --nogui。它会停止并写入 eula.txt。用户必须接受 EULA；仅在用户同意后将 eula=true 设置为 true。
4. server.properties 中的设置: 在树莓派上将 view-distance 设置为 6 到 8，将 simulation-distance 设置为 4 到 6；online-mode=true 可保持账户验证。
5. 将其作为 systemd 服务运行，设置 Restart=on-failure 和 WorkingDirectory，以便在开机后启动；使用 journalctl -u NAME 读取错误。
6. 插件 (Paper): 将 .jar 文件放入 plugins/ 并重启；检查日志是否有错误。
7. 同一网络上的玩家使用树莓派的本地地址和端口 25565 加入；从互联网访问需要端口转发或隧道。
陷阱: 内存不足（-Xmx 对树莓派的内存来说太高）；强制关闭服务器导致世界损坏（请使用 stop 命令）；负载下电源供应不足。
