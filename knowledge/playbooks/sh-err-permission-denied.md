title: Fix 'Permission denied' in the shell
keywords: permission denied, izin reddedildi
1. Check ls -l; add execute with chmod +x for scripts; use sudo only for system files.
Pitfalls: chmod 777.
