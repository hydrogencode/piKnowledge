source: 2f3666d22a46
title: 複数のユーザーが書き込めるフォルダー
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. グループを作成し、ユーザーを追加します: sudo groupadd team, sudo usermod -aG team USER。
2. フォルダーを作成します: sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (2は新しいファイルにグループを維持します)。
3. より詳細な制御を行うにはACLを使用します: sudo setfacl -m g:team:rwx /srv/shared および -d を使用したデフォルトACL。
4. グループに追加された後、ユーザーは再度ログインする必要があります。
Pitfalls: プライベートumaskで作成された新しいファイル、setgidビットの忘却。
