source: 2174d1798241
título: Minetest (Luanti) en una Raspberry Pi
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. Instalar: sudo apt-get install -y minetest (el binario es /usr/games/minetest; el PATH de root podría no incluir /usr/games).
2. Iniciar como el usuario de escritorio para que aparezca la ventana: minetest &, o directamente en un mundo: minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game.
3. Si dice que no puede escribir debug.txt (Permiso denegado), ~/.minetest pertenece a root por una ejecución previa como root: devuélvaselo al usuario con chown.
4. Un error de segmentación justo al inicio usualmente significa que se inició como root sin una pantalla, o el controlador de GPU falló; inícielo como el usuario con DISPLAY=:0.
5. Controles: w a s d moverse (mantener la tecla), espacio saltar, ratón mirar, clic izquierdo cavar, clic derecho colocar, i inventario, Escape menú y libera el ratón, F5 vista de cámara.
6. Ajustes para velocidad en una Pi: en el menú reduzca el rango de visión, desactive la iluminación suave y los sombreadores.
7. Para salir, use Escape y luego Exit to OS para que el mundo se guarde.
