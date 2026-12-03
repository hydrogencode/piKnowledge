title: Check pending updates with apt list --upgradable
keywords: apt list upgradable, guncellenebilir paketler, apt guncelleme kontrolu
1. Run apt update first to refresh the package lists.
2. Run apt list --upgradable to see which installed packages have newer versions available.
3. Review the list before running a full upgrade if you want to check for anything risky.
4. Use apt upgrade to install all the listed updates at once.
Pitfalls: the list only reflects the last apt update; run it again if you've waited a while since checking.
