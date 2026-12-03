title: Install Node.js on a Pi
keywords: node, nodejs, npm, javascript runtime, node kur, nvm
1. Debian's nodejs package is easy but older; for a recent version use the official ARM64 builds or nvm.
2. Check with node -v and npm -v.
3. Install packages per project (npm install) rather than globally with sudo.
4. Use a process manager (systemd service) for long-running apps.
Pitfalls: sudo npm install -g causing permission problems; x86-only native modules.
