title: Set a service's working folder with WorkingDirectory
keywords: systemd workingdirectory, servis calisma dizini, relative path servis
1. Add a WorkingDirectory= line to the [Service] section of the unit file.
2. Set it to the folder that any relative paths used by the service's command should resolve against.
3. Reload systemd and restart the service after changing the unit file.
4. Use an absolute path in ExecStart regardless, to avoid depending entirely on this setting.
Pitfalls: a service that assumes it starts from a particular folder will fail mysteriously if WorkingDirectory isn't set to match.
