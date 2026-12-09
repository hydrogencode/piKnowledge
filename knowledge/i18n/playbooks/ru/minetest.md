source: 2174d1798241
title: Minetest (Luanti) на Raspberry Pi
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. Установка: sudo apt-get install -y minetest (бинарный файл находится в /usr/games/minetest; PATH пользователя root может не включать /usr/games).
2. Запустите от имени пользователя рабочего стола, чтобы появилось окно: minetest &, или сразу в мир: minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game.
3. Если появляется ошибка записи debug.txt (Permission denied), значит ~/.minetest принадлежит root из-за предыдущего запуска от root: верните права пользователю с помощью chown.
4. Ошибка сегментации (segmentation fault) сразу при запуске обычно означает, что программа была запущена от root без дисплея или произошел сбой драйвера GPU; запустите от пользователя с DISPLAY=:0.
5. Управление: w a s d движение (удерживайте клавишу), space прыжок, мышь обзор, левый клик копать, правый клик ставить, i инвентарь, Escape меню и освобождение мыши, F5 вид камеры.
6. Настройки для скорости на Pi: в меню уменьшите дальность прорисовки, отключите плавное освещение и шейдеры.
7. Чтобы выйти, используйте Escape, затем Exit to OS, чтобы мир сохранился.
