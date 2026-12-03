title: Permission denied errors
keywords: permission denied, erişim reddedildi, izin hatası, yetki yok, operation not permitted
1. Read which file or device is denied in the error.
2. Files: check ls -l and fix ownership for the right user.
3. Devices (camera, serial, GPIO): add the user to the matching group and log in again.
4. Use sudo only for system changes, not for user programs.
Pitfalls: chmod 777 as a fix.
