source: 37dfdb458d3f
title: 树莓派远程访问（SSH、VNC、文件共享）
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH：sudo systemctl enable --now ssh；在同一网络中使用 ssh USER@PI-ADDRESS 进行连接。使用 hostname -I 检查地址。
2. 远程桌面：Raspberry Pi OS 包含一个 VNC 服务器（raspi-config nonint do_vnc 0，或在 Wayland 上使用 wayvnc）；在手机或电脑上使用 VNC 查看器应用。
3. 复制文件：scp FILE USER@PI-ADDRESS:~/ 或使用 SFTP 应用；对于 Windows 共享，安装 samba 并共享一个文件夹，而不是整个 home 目录。
4. 保持密码强度高，不要在路由器上开放这些 ports；若要从外部访问家庭网络，请改用 VPN 或隧道。
5. 永远不要在没有退路的情况下更改网络设置，以免切断当前连接。
Pitfalls：新镜像上 SSH 默认关闭；树莓派地址发生变化（在路由器中保留它）；防火墙规则阻止了端口。
