source: 37dfdb458d3f
title: Fernzugriff auf den Pi (SSH, VNC, Dateifreigabe)
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH: sudo systemctl enable --now ssh; verbinden Sie sich mit ssh USER@PI-ADDRESS aus demselben Netzwerk. Überprüfen Sie die Adresse mit hostname -I.
2. Remote-Desktop: Raspberry Pi OS enthält einen VNC-Server (raspi-config nonint do_vnc 0 oder wayvnc unter Wayland); verwenden Sie eine VNC-Viewer-App auf dem Telefon oder PC.
3. Dateien kopieren: scp FILE USER@PI-ADDRESS:~/ oder eine SFTP-App; für die Windows-Freigabe installieren Sie samba und geben Sie einen Ordner frei, nicht das gesamte Home-Verzeichnis.
4. Halten Sie Passwörter stark und öffnen Sie diese Ports nicht im Router; verwenden Sie stattdessen für den Zugriff von außerhalb des Hauses ein VPN oder einen Tunnel.
5. Ändern Sie niemals Netzwerkeinstellungen auf eine Weise, die die aktuelle Verbindung ohne Rückweg trennen könnte.
Fallen: SSH ist bei neuen Images deaktiviert; die Adresse des Pi ändert sich (reservieren Sie sie im Router); Firewall-Regeln blockieren den Port.
