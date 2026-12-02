title: Open and use desktop programs correctly
keywords: open, aç, başlat, launch, start app, program aç, uygulama aç, pencere, window, chromium, chrome, vlc, libreoffice, file manager, desktop
1. Start desktop programs as the logged-in user with DISPLAY=:0 and that user's XAUTHORITY; programs started as root do not show on the user's screen or need unsafe flags.
2. Start in the background, wait 2 to 5 seconds, then take a screenshot to confirm the window opened. An exit code 0 from a background start proves nothing.
3. Interact through screen control (click, type, keys) using coordinates from the latest screenshot; take a new screenshot after each important action.
4. If a dialog appears (update notice, first-run wizard), read it and close or answer it before continuing.
5. Leave the program the user asked for open at the end; close test leftovers.
6. Files created by root in the user's home must be given back to the user (chown), or the user cannot open or delete them.
Pitfalls: two copies of the same program; the window behind another window; acting on an old screenshot.
