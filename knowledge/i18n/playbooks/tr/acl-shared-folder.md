source: 2f3666d22a46
title: Birden fazla kullanıcının yazabileceği bir klasör
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. Bir grup oluşturun ve kullanıcıları ekleyin: sudo groupadd team, sudo usermod -aG team USER.
2. Klasörü oluşturun: sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (2 sayısı yeni dosyalarda grubu korur).
3. Daha hassas kontrol için ACL'leri kullanın: sudo setfacl -m g:team:rwx /srv/shared ve -d ile varsayılan ACL'ler.
4. Kullanıcılar gruba eklendikten sonra tekrar giriş yapmalıdır.
Pitfalls: private umask ile oluşturulan yeni dosyalar; setgid bitini unutmak.
