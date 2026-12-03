title: Keep secrets out of unit files with EnvironmentFile
keywords: systemd environmentfile kullanimi, sir dosyasi ayirma, unit dosyasi temiz
1. Create a separate file containing key-value environment variable pairs.
2. Reference it in the unit file's [Service] section with EnvironmentFile=.
3. Restrict permissions on that file so only the necessary user can read it.
4. Reload systemd and restart the service after updating either file.
Pitfalls: a unit file left readable by everyone while secrets live only in the referenced file still needs that referenced file's permissions locked down separately.
