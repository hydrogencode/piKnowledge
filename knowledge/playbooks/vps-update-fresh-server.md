title: Update a freshly rented VPS before anything else
keywords: vps ilk guncelleme, yeni sunucu kurulum oncesi, guvenlik yamasi eksik
1. Connect to the new VPS and run the package manager's update command first.
2. Apply all available security updates before installing or configuring anything else.
3. Reboot if the update included a kernel update, to actually apply it.
4. Make this update step a standard part of your setup checklist for every new server.
Pitfalls: installing and configuring services on a server before updating it can mean deploying on top of already-known vulnerabilities.
