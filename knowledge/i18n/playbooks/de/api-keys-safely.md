source: b2dfdb024db4
title: API-Schlüssel und Passwörter im Code verwalten
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. Bewahren Sie Geheimnisse in Umgebungsvariablen oder einer Datei mit dem Modus 600 außerhalb des Code-Ordners auf.
2. Laden Sie diese beim Start und geben Sie sie niemals aus; maskieren Sie sie in Protokollen.
3. Fügen Sie die Datei mit den Geheimnissen zu .gitignore hinzu.
4. Wenn ein Schlüssel durchsickert, sollte der Benutzer ihn widerrufen und einen neuen erstellen.
Pitfalls: Schlüssel in Screenshots, Protokollen oder der Git-Historie.
