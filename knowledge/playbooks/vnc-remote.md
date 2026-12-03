title: Remote desktop with VNC
keywords: vnc, uzak masaüstü, remote desktop, realvnc, wayvnc, ekranı uzaktan gör
1. Turn on VNC with sudo raspi-config nonint do_vnc 0 (WayVNC on Wayland, RealVNC on X11).
2. Connect with a VNC viewer to the Pi's address.
3. Without a monitor, set a fixed headless resolution in raspi-config.
4. Use it on the local network or through a VPN.
Pitfalls: black screen without a configured headless resolution.
