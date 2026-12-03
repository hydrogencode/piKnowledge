source: 2f3666d22a46
title: Папка с возможностью записи для нескольких пользователей
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. Создайте группу и добавьте пользователей: sudo groupadd team, sudo usaldmod -aG team USER.
2. Создайте папку: sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (цифра 2 сохраняет группу для новых файлов).
3. Для более точной настройки используйте ACL: sudo setfacl -m g:team:rwx /srv/shared и ACL по умолчанию с помощью -d.
4. Пользователи должны снова войти в систему после добавления в группу.
Pitfalls: новые файлы, созданные с личной маской umask; забытый бит setgid.
