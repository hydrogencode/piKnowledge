title: Run a service as a normal user
keywords: user service, systemctl --user, kullanıcı servisi, linger
1. Put units in the user's systemd user folder and use systemctl --user.
2. Enable lingering (loginctl enable-linger USER) so it runs without a login.
3. Good for programs that need the user's files or sound.
Pitfalls: forgetting linger.
