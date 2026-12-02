title: Remote access to the Pi (SSH, VNC, file sharing)
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH: sudo systemctl enable --now ssh; connect with ssh USER@PI-ADDRESS from the same network. Check the address with hostname -I.
2. Remote desktop: Raspberry Pi OS includes a VNC server (raspi-config nonint do_vnc 0, or wayvnc on Wayland); use a VNC viewer app on the phone or PC.
3. Copy files: scp FILE USER@PI-ADDRESS:~/ or an SFTP app; for Windows sharing install samba and share one folder, not the whole home.
4. Keep passwords strong and do not open these ports on the router; for access from outside the home use a VPN or a tunnel instead.
5. Never change network settings in a way that could cut the current connection without a way back.
Pitfalls: SSH turned off on new images; the Pi's address changing (reserve it in the router); firewall rules blocking the port.
