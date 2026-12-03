title: Copy and remove whole directory trees with shutil
keywords: python shutil kullanimi, klasor kopyalama silme, dosya agaci islemleri
1. Import shutil and use copytree to copy an entire directory structure to a new location.
2. Use rmtree to remove a directory and everything inside it.
3. Use move to relocate a file or folder, which works across filesystems unlike os.rename.
4. Wrap destructive calls like rmtree in a confirmation step for anything user-triggered.
Pitfalls: rmtree permanently deletes its target with no recycle bin step, so double-check the path before calling it.
