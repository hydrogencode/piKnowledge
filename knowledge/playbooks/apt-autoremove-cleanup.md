title: Clean up unused dependencies with apt autoremove
keywords: apt autoremove, gereksiz paket temizleme, bagimlilik temizligi, disk alani bosaltma apt
1. Run apt autoremove to remove packages that were installed only as dependencies and are no longer needed.
2. Review the list of packages it proposes to remove before confirming.
3. Run it after uninstalling a larger package, since its dependencies are often left behind.
4. Combine with apt clean to also remove cached package files and free more disk space.
Pitfalls: autoremove occasionally flags a package still needed by something installed outside apt's tracking; check the list before confirming.
