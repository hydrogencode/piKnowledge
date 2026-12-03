title: Official touchscreen and small displays
keywords: dokunmatik ekran, touchscreen, 7 inç ekran, dsi display, ekran döndür, rotate screen
1. The official DSI touchscreen works out of the box on current Pi OS.
2. Rotate the screen in Screen Configuration (Wayland: wlr-randr --output NAME --transform 90).
3. Touch rotation may need a matching setting; check after rotating.
4. Turn on the on-screen keyboard for touch-only use.
Pitfalls: rotating the display but not the touch input.
