source: 0171a2a4d4be
título: Iniciar un programa automáticamente después de iniciar sesión
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. Programas GUI: un archivo .desktop en la carpeta autostart del usuario en .config.
2. Programas en segundo plano: un servicio systemd en su lugar.
3. Pruebe cerrando e iniciando sesión o reiniciando (pregunte primero al usuario).
Errores comunes: poner aplicaciones GUI en servicios root.
