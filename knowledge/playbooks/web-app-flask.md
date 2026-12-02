title: Build and run a small web app (Flask)
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. Install: sudo apt-get install -y python3-flask (or a venv with pip install flask).
2. Put the app in its own folder: app.py, templates/ for HTML, static/ for CSS and JS.
3. Run on all interfaces when other devices must reach it: app.run(host set to all interfaces, port 5000). Keep debug off for anything long running.
4. Test without a browser: python3 -c with app.test_client().get('/') and check status_code 200 and the text.
5. Then open it in Chromium as the desktop user and take a screenshot to check the page looks right.
6. Keep it running after the task: a systemd service with WorkingDirectory and Restart=on-failure.
7. Store data in SQLite (sqlite3 module) instead of a text file when there are many records.
Pitfalls: port already in use (find it with ss -ltnp); template not found (wrong folder name); forgetting to restart after code changes.
