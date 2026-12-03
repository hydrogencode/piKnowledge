source: 2f3666d22a46
title: Un dossier dans lequel plusieurs utilisateurs peuvent écrire
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. Créez un groupe et ajoutez les utilisateurs : sudo groupadd team, sudo usermod -aG team USER.
2. Créez le dossier : sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (le 2 conserve le groupe sur les nouveaux fichiers).
3. Pour un contrôle plus précis, utilisez les ACL : sudo setfacl -m g:team:rwx /srv/shared et les ACL par défaut avec -d.
4. Les utilisateurs doivent se reconnecter après avoir été ajoutés au groupe.
Pitfalls: new files created with a private umask; forgetting the setgid bit.
