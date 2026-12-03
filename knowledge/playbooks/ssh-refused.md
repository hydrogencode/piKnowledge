title: Cannot connect with SSH
keywords: ssh bağlanmıyor, connection refused, ssh timeout, ssh hatası, permission denied publickey
1. Refused: the SSH service is off (sudo systemctl enable --now ssh).
2. Timeout: wrong address or network; check the Pi's address with hostname -I on the Pi.
3. Permission denied: wrong user or password, or key not installed.
4. Host key changed warning after reinstalling: remove the old entry with ssh-keygen -R HOST on the client.
Pitfalls: a firewall blocking port 22.
