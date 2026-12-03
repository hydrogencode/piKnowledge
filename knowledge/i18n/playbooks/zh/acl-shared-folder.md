source: 2f3666d22a46
title: 多个用户可写入的文件夹
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. 创建一个组并添加用户：sudo groupadd team，sudo usermod -aG team USER。
2. 创建文件夹：sudo mkdir /srv/shared，sudo chgrp team /srv/shared，sudo chmod 2775 /srv/shared（其中 2 用于在新文件上保留组权限）。
3. 若需更精细的控制可使用 ACL：sudo setfacl -m g:team:rwx /srv/shared，并通过 -d 设置默认 ACL。
4. 用户被添加到组后必须重新登录。
Pitfalls: new files created with a private umask; forgetting the setgid bit.
