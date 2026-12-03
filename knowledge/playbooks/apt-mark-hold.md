title: Prevent a specific package from upgrading with apt-mark hold
keywords: apt mark hold, paket guncellemesini durdurma, surum sabitleme, apt hold
1. Run apt-mark hold followed by the package name to freeze it at its current version.
2. Confirm the hold with apt-mark showhold to list every held package.
3. Remove the hold later with apt-mark unhold when it's safe to upgrade again.
4. Held packages are skipped by apt upgrade but can still be installed explicitly if needed.
Pitfalls: a held package can fall behind on security fixes, so remove the hold once the reason for it is resolved.
