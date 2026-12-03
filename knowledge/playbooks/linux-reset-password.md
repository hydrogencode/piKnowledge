title: Reset a forgotten user password
keywords: şifre unuttum, parola sıfırla
1. With physical access: add init=/bin/sh to cmdline.txt, remount root rw, run passwd for the user, then undo the change.
2. Only on machines you own.
Pitfalls: leaving the boot change in place.
