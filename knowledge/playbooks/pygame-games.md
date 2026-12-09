title: Make a small playable game
keywords: oyun yap, make a game, yılan, snake, tetris, pong, flappy, platform oyunu, pygame, oyun yaz, game, mini oyun
1. For a desktop game use pygame (python3-pygame); for a browser game, one HTML file with a canvas and JavaScript.
2. Keep the loop simple: handle events, update, draw, clock.tick(60). Show the score and a clear game over screen with restart.
3. Controls must be listed on screen (arrow keys, space). Start with a small window (800x600).
4. Run it as the desktop user so the window appears; take a screenshot to check it really runs.
5. Test it by playing a few seconds with screen control (hold the keys) before saying it is playable.
6. Save it where the user can find it and tell them how to start it.
Pitfalls: the game runs but the window opened as root on no screen; too fast without clock.tick; crashing on the first collision.
