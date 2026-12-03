title: A folder several users can write to
keywords: ortak klasör, shared folder, birlikte kullan, group write, setgid, acl, paylaşılan
1. Create a group and add the users: sudo groupadd team, sudo usermod -aG team USER.
2. Make the folder: sudo mkdir /srv/shared, sudo chgrp team /srv/shared, sudo chmod 2775 /srv/shared (the 2 keeps the group on new files).
3. For finer control use ACLs: sudo setfacl -m g:team:rwx /srv/shared and default ACLs with -d.
4. Users must log in again after being added to the group.
Pitfalls: new files created with a private umask; forgetting the setgid bit.
