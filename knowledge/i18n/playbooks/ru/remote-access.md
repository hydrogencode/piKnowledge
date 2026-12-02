source: 37dfdb458d3f
title: Удаленный доступ к Pi (SSH, VNC, обмен файлами)
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH: sudo systemctl enable --now ssh; connect with ssh USER@PI-ADDRESS from the same network. Check the address with hostname -I.
2. Удаленный рабочий стол: Raspberry Pi OS включает VNC-сервер (raspi-config nonint do_vnc 0, или wayvnc на Wayland); используйте приложение VNC viewer на телефоне или ПК.
3. Копирование файлов: scp FILE USER@PI-ADDRESS:~/ или приложение SFTP; для общего доступа из Windows установите samba и поделитесь одной папкой, а не всей домашней директорией.
4. Поддерживайте надежность паролей и не открывайте эти порты на роутере; для доступа извне используйте VPN или туннель.
5. Никогда не изменяйте сетевые настройки так, чтобы отключить текущее соединение без возможности вернуться.
Pitfalls: SSH turned off on new images; the Pi's address changing (reserve it in the router); firewall rules blocking the port.
