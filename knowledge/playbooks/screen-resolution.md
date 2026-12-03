title: Change screen resolution and rotation
keywords: çözünürlük, resolution, ekran ayarı, rotate screen, ekran döndür, display settings
1. Wayland: wlr-randr lists outputs; set with --output NAME --mode WxH or --transform 90.
2. X11: xrandr --output NAME --mode WxH.
3. Make it permanent with the Screen Configuration tool.
4. Headless VNC: set the virtual resolution in raspi-config.
Pitfalls: unsupported modes giving a black screen.
