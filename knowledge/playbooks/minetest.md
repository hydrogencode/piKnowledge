title: Minetest (Luanti) on a Raspberry Pi
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. Install: sudo apt-get install -y minetest (the binary is /usr/games/minetest; root's PATH may not include /usr/games).
2. Start as the desktop user so the window appears: minetest &, or straight into a world: minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game.
3. If it says it cannot write debug.txt (Permission denied), ~/.minetest belongs to root from an earlier root run: give it back to the user with chown.
4. A segmentation fault right at start usually means it was started as root without a display, or the GPU driver failed; start it as the user with DISPLAY=:0.
5. Controls: w a s d move (hold the key), space jump, mouse look, left click dig, right click place, i inventory, Escape menu and frees the mouse, F5 camera view.
6. Settings for speed on a Pi: in the menu lower the viewing range, turn off smooth lighting and shaders.
7. To leave, use Escape then Exit to OS so the world is saved.
