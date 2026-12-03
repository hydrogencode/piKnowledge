title: Resume an interrupted package install with dpkg --configure -a
keywords: dpkg configure -a kullanimi, kesintiye ugrayan kurulum, apt yarim kalan kurulum
1. Run sudo dpkg --configure -a to finish configuring any packages left in a half-installed state.
2. Use this after an interrupted apt operation, such as a power loss during an upgrade.
3. Run apt update and apt upgrade again afterward to confirm the system is fully consistent.
4. Check for any error messages during the configure step that point to a deeper problem.
Pitfalls: skipping this step after an interrupted install can leave the package manager in a broken state for unrelated future operations.
