title: Fix a broken browser profile
keywords: tarayıcı açılmıyor, chromium bozuldu
1. Remove Singleton lock files after a crash; as last resort move the profile folder aside.
Pitfalls: deleting the profile with saved data.
