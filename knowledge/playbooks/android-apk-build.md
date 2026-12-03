title: Build an Android app on Linux
keywords: android uygulama, apk derle, apk build, android studio, gradle android
1. Android Studio does not support ARM Linux; build on a PC, or use command-line tools where possible.
2. Small apps can be built with the SDK command-line tools and gradle on a 64-bit OS with enough RAM.
3. Sign release builds with the user's keystore; never share the keystore password.
Pitfalls: running out of memory; x86-only build tools.
