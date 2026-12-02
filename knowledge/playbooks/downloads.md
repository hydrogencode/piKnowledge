title: Get software and files the right way
keywords: download, indir, install, kur, yükle, installer, deb, appimage, release, github, launcher, jar, zip, captcha
1. First try the package manager: apt-cache search NAME, then sudo apt-get install -y PACKAGE. It is the safest and fits the Pi's CPU.
2. Next, the project's GitHub releases: the releases API lists assets; pick the one for the CPU (arm64 or aarch64 on 64-bit Pi OS, armhf on 32-bit). Avoid x86_64 or amd64 builds.
3. Download with curl -fL -o FILE URL, then check with file FILE: an HTML file means an error or login page. Compare sha256sum if the project publishes it.
4. A CAPTCHA or "are you human" page: do not solve or bypass it. Ask the user for help and at the same time look for the same file from another official source.
5. AppImage: chmod +x, then run as the desktop user. Java .jar: run with java -jar. Archives: check the type, then unpack into a folder of its own.
6. Do not run unknown install scripts piped into a shell; download first, read, then run.
Pitfalls: wrong CPU architecture (cannot execute binary file); an error page saved under the expected name; downloading into root's home where the user cannot see it.
