title: Fix PermissionError
keywords: permissionerror, izin hatası python
1. Check file owner and mode; write to the user's folders instead of system ones.
Pitfalls: using sudo to fix it.
