title: Fix display resolution from the command line with xrandr
keywords: xrandr cozunurluk, ekran ayari komut satiri, refresh rate degistirme, cozunurluk sorunu
1. Run xrandr with no arguments to list connected displays and their supported modes.
2. Use xrandr --output with --mode to set a specific resolution for a display.
3. Add --rate to also set a specific refresh rate if the default doesn't look right.
4. Save working settings in a startup script so they apply automatically each login.
Pitfalls: xrandr only works under X11; it has no effect on a Wayland session.
