title: Wayland or X11 differences
keywords: wayland mi x11 mi, xdotool çalışmıyor
1. echo $XDG_SESSION_TYPE tells which; many X11 tools (xdotool, scrot) do not work on Wayland.
2. Switch in raspi-config Advanced Options if a tool needs X11.
Pitfalls: using X11 tools on Wayland.
