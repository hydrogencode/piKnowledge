title: Add, change and remove Linux users
keywords: kullanıcı ekle, kullanıcı oluştur, add user, create user, delete user, kullanıcı sil, adduser, useradd, usermod, group, grup
1. Create a user with sudo adduser NAME (asks for a password, makes the home folder); for a service account use sudo useradd --system --no-create-home NAME.
2. Add the user to groups with sudo usermod -aG GROUP NAME; -a is required, otherwise the user is removed from other groups.
3. Common groups on a Pi: sudo (admin), video (camera), audio, gpio, i2c, spi, dialout (serial ports), plugdev.
4. Group changes apply after the user logs in again; check with id NAME.
5. Remove a user with sudo deluser NAME, adding --remove-home only if the user asked to delete their files.
6. Never remove or rename the desktop user the agent works for.
Pitfalls: forgetting -a in usermod -G; deleting a home folder with data; editing the user database files by hand.
