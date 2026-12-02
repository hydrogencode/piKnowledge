source: aac3b8324a6c
title: Erstellen und Ausführen einer kleinen Web-App (Flask)
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. Installieren: sudo apt-get install -y python3-flask (oder ein venv mit pip install flask).
2. Legen Sie die App in einen eigenen Ordner: app.py, templates/ für HTML, static/ für CSS und JS.
3. Auf allen Schnittstellen ausführen, wenn andere Geräte darauf zugreifen müssen: app.run(host auf alle Schnittstellen gesetzt, Port 5000). Lassen Sie das Debugging für länger laufende Dienste ausgeschaltet.
4. Ohne Browser testen: python3 -c mit app.test_client().get('/') und status_code 200 sowie den Text überprüfen.
5. Öffnen Sie es dann in Chromium als Desktop-Benutzer und machen Sie einen Screenshot, um zu überprüfen, ob die Seite richtig aussieht.
6. Nach der Aufgabe weiterlaufen lassen: ein systemd-Dienst mit WorkingDirectory und Restart=on-failure.
7. Speichern Sie Daten in SQLite (sqlite3-Modul) anstelle einer Textdatei, wenn es viele Datensätze gibt.
Pitfalls: Port bereits in Verwendung (finden mit ss -ltnp); Vorlage nicht gefunden (falscher Ordnername); Vergessen, nach Code-Änderungen neu zu starten.
