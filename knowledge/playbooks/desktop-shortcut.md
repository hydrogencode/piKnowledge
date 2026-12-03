title: Create a desktop or menu shortcut
keywords: kısayol, shortcut, masaüstü simgesi, desktop icon, menü öğesi, .desktop
1. Write a .desktop file with the Name, the command line with full path, the Icon and Type=Application keys.
2. Put it in the user's Desktop folder or in their applications folder for the menu.
3. Make it owned by the user; mark it executable or trusted if the desktop asks.
4. Test by double-clicking or launching from the menu.
Pitfalls: relative paths in Exec; owned by root.
