source: 0171a2a4d4be
title: 登录后自动启动程序
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. 图形界面程序：在 .config 中的用户 autostart 文件夹里放置一个 .desktop 文件。
2. 后台程序：改用 systemd 服务。
3. 通过注销并重新登录或重启来测试（先询问用户）。
避坑指南：将 GUI 应用放在 root 服务中。
