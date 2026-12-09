source: 2174d1798241
标题：树莓派上的 Minetest (Luanti)
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. 安装：sudo apt-get install -y minetest (二进制文件位于 /usr/games/minetest；root 的 PATH 可能不包含 /usr/games)。
2. 以桌面用户身份启动以显示窗口：minetest &，或直接进入世界：minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game。
3. 如果提示无法写入 debug.txt (Permission denied)，说明 ~/.minetest 因之前以 root 身份运行而归 root 所有：使用 chown 将其归还给用户。
4. 启动时出现段错误通常意味着它在没有显示器的情况下以 root 身份启动，或者 GPU 驱动程序失败；请以用户身份并使用 DISPLAY=:0 启动它。
5. 控制：w a s d 移动（按住按键），空格跳跃，鼠标观察，左键挖掘，右键放置，i 背包，Escape 菜单并释放鼠标，F5 摄像机视角。
6. 树莓派上的速度设置：在菜单中降低视野范围，关闭平滑光照和着色器。
7. 要离开，请使用 Escape 然后选择 Exit to OS 以保存世界。
