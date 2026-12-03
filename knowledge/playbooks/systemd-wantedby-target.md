title: Control autostart with a unit's WantedBy target
keywords: systemd wantedby, otomatik baslatma hedefi, multi user target, servis aktif etme
1. Add a WantedBy=multi-user.target line to the [Install] section of a service unit.
2. Run systemctl enable to create the symlink that makes the service start at that target.
3. Use systemctl disable to remove the symlink without deleting the unit file itself.
4. Check which targets a unit is wanted by with systemctl list-dependencies.
Pitfalls: enabling a service doesn't start it immediately; use systemctl start for that, or reboot.
