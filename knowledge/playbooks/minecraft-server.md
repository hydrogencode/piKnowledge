title: Run a Minecraft Java server on a Raspberry Pi
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Install Java 21: sudo apt-get install -y openjdk-21-jre-headless; check with java -version.
2. Make a folder (for example ~/mcserver) and get the server jar from the official Paper downloads (or the official vanilla server jar). Check the file with file NAME; it must be a Java archive, not HTML.
3. First start: java -Xms1G -Xmx2G -jar server.jar --nogui. It stops and writes eula.txt. The user must accept the EULA; set eula=true only when the user agreed.
4. Settings in server.properties: view-distance 6 to 8 and simulation-distance 4 to 6 on a Pi; online-mode=true keeps accounts verified.
5. Run it as a systemd service with Restart=on-failure and WorkingDirectory set, so it starts after boot; read errors with journalctl -u NAME.
6. Plugins (Paper): put .jar files into plugins/ and restart; check the log for errors.
7. Players on the same network join with the Pi's local address and port 25565; reaching it from the internet needs port forwarding or a tunnel.
Pitfalls: running out of memory (-Xmx too high for the Pi's RAM); world corruption from killing the server (use the stop command); weak power supply under load.
