source: aac3b8324a6c
title: Construir y ejecutar una pequeña aplicación web (Flask)
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. Install: sudo apt-get install -y python3-flask (o un venv con pip install flask).
2. Put the app in its own folder: app.py, templates/ para HTML, static/ para CSS y JS.
3. Run on all interfaces when other devices must reach it: app.run(host configurado a todas las interfaces, puerto 5000). Mantén el debug desactivado para cualquier proceso de larga duración.
4. Test without a browser: python3 -c con app.test_client().get('/') y comprueba que status_code sea 200 y el texto.
5. Then open it in Chromium as the desktop user and take a screenshot to check the page looks right.
6. Keep it running after the task: un servicio systemd con WorkingDirectory y Restart=on-failure.
7. Store data in SQLite (módulo sqlite3) en lugar de un archivo de texto cuando haya muchos registros.
Pitfalls: puerto ya en uso (encuéntralo con ss -ltnp); plantilla no encontrada (nombre de carpeta incorrecto); olvidar reiniciar tras cambios de código.
