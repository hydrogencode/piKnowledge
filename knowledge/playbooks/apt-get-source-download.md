title: Download a package's source with apt-get source
keywords: apt-get source kullanimi, paket kaynak kodu indirme, ozel surum derleme
1. Add a deb-src line to the package sources if it isn't already enabled.
2. Run apt update, then apt-get source followed by the package name.
3. The command downloads the source package into the current directory.
4. Build a customized version from the source if the default package doesn't fit your needs.
Pitfalls: building from source requires separately installing build dependencies, which apt-get source alone doesn't fetch.
