title: SSH key login
keywords: ssh key, ssh anahtarı, şifresiz ssh, authorized_keys, ssh-keygen, public key, ssh copy
1. Create a key on the client: ssh-keygen -t ed25519 (press Enter for the default path, set a passphrase if the user wants).
2. Copy it to the Pi with ssh-copy-id USER@PI-ADDRESS, which adds the public key to the user's allowed keys list.
3. Permissions must be strict: the user's ssh folder 700 and the allowed keys file 600, owned by the user.
4. Test the key login in a new terminal before changing anything else.
5. Only after key login works, password login may be turned off with PasswordAuthentication no in sshd_config.
6. Never print or share private keys (files without .pub).
Pitfalls: locking yourself out by disabling passwords before testing keys; wrong ownership of .ssh makes sshd ignore the key.
