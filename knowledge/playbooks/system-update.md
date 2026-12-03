title: Update the system safely
keywords: güncelle, update, upgrade, apt upgrade, sistem güncellemesi, full-upgrade, yeni sürüm
1. Refresh and upgrade: sudo apt update then sudo apt full-upgrade -y.
2. Check free disk space first (df -h /); upgrades need several hundred MB.
3. Do not interrupt an upgrade; if it was interrupted, run sudo dpkg --configure -a.
4. Reboot when the kernel or firmware was updated (/var/run/reboot-required exists); ask the user first if something important runs.
5. Never jump between Debian releases (for example bullseye to bookworm) unless the user asked; a fresh install is safer.
Pitfalls: running out of space mid-upgrade; upgrading during a long task the user is waiting for.
