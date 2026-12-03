title: Find which package installed a file with dpkg -L
keywords: dpkg -L kullanimi, paket dosya listesi, hangi paket kurdu, debian paket sorgulama
1. Run dpkg -L followed by a package name to list every file it installed.
2. Use dpkg -S followed by a file path to find which package owns a specific existing file.
3. Combine this with apt-cache show for a package's description and version details.
4. Use this when tracking down an unfamiliar binary or config file on the system.
Pitfalls: dpkg -S only works for files actually tracked by dpkg; files created by scripts or manual installs won't show up.
