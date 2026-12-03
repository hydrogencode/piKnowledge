source: 2f3666d22a46
title: Ein Ordner, in den mehrere Benutzer schreiben können
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. Erstellen Sie eine Gruppe und fügen Sie die Benutzer hinzu: sudo groupadd team, sudo usermod -aG team USER.
2. Erstellen Sie den Ordner: sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (die 2 behält die Gruppe bei neuen Dateien bei).
3. Für eine genauere Steuerung verwenden Sie ACLs: sudo setfacl -m g:team:rwx /srv/shared und Standard-ACLs mit -d.
4. Benutzer müssen sich nach dem Hinzufügen zur Gruppe erneut anmelden.
Pitfalls: neue Dateien, die mit einer privaten umask erstellt wurden; Vergessen des setgid-Bits.
