source: 37dfdb458d3f
title: Acceso remoto a la Pi (SSH, VNC, compartición de archivos)
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH: sudo systemctl enable --now ssh; conéctate con ssh USER@PI-ADDRESS desde la misma red. Comprueba la dirección con hostname -I.
2. Escritorio remoto: Raspberry Pi OS incluye un servidor VNC (raspi-config nonint do_vnc 0, o wayvnc en Wayland); usa una aplicación de visualización VNC en el teléfono o PC.
3. Copiar archivos: scp FILE USER@PI-ADDRESS:~/ o una aplicación SFTP; para compartir en Windows instala samba y comparte una sola carpeta, no todo el directorio home.
4. Mantén las contraseñas seguras y no abras estos puertos en el router; para acceder desde fuera de casa usa una VPN o un túnel en su lugar.
5. Nunca cambies la configuración de red de forma que pueda cortar la conexión actual sin una vía de retorno.
Pitfalls: SSH desactivado en nuevas imágenes; la dirección de la Pi cambiando (resérvala en el router); reglas del cortafuegos bloqueando el puerto.
