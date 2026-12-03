title: Change the Pi's name on the network
keywords: hostname, cihaz adı, bilgisayar adı, rename pi, network name, isim değiştir
1. Change it with sudo raspi-config nonint do_hostname NEWNAME (updates /etc/hostname and /etc/hosts).
2. Reboot or restart networking for the new name to appear.
3. Reach it on the local network by the new name followed by the local mDNS suffix (avahi-daemon).
4. Use only letters, digits and hyphens.
Pitfalls: editing /etc/hostname without /etc/hosts gives sudo 'unable to resolve host' warnings.
