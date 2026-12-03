source: 2f3666d22a46
title: Una carpeta en la que varios usuarios pueden escribir
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. Cree un grupo y añada a los usuarios: sudo groupadd team, sudo usermod -aG team USER.
2. Cree la carpeta: sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (el 2 mantiene el grupo en los archivos nuevos).
3. Para un control más preciso use ACLs: sudo setfacl -m g:team:rwx /srv/shared y ACLs predeterminadas con -d.
4. Los usuarios deben volver a iniciar sesión después de ser añadidos al grupo.
Pitfalls: archivos nuevos creados con un umask privado; olvidar el bit setgid.
