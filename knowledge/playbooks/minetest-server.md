title: Run a Minetest server
keywords: minetest server, luanti server, oyun sunucusu, multiplayer minetest, arkadaşlarla oyna
1. Install minetest-server; run minetestserver --world PATH --gameid minetest_game.
2. Default port is 30000 UDP; friends on the same network join with the Pi's address.
3. Run it as a systemd service; back up the world folder.
4. Mods go into the world's worldmods folder.
Pitfalls: UDP port blocked; world corruption without backups.
