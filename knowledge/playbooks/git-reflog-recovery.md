title: Recover a lost commit with git reflog
keywords: git reflog kullanimi, kaybolan commit kurtarma, reset sonrasi geri alma
1. Run git reflog to see a history of where HEAD has pointed, including before a reset.
2. Find the entry corresponding to the state you want to recover.
3. Use git checkout or git reset with that commit hash to get back to it.
4. Act quickly, since reflog entries eventually expire and get garbage collected.
Pitfalls: a hard reset followed by a long period of inactivity can let the old commits get garbage collected before you recover them.
