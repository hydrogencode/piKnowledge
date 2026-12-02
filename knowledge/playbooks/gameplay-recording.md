title: Play a game and record real gameplay
keywords: gameplay, play, playing, record, recording, game video, short, shorts, reels, oyna, oynarken, oynanış, oyun videosu, kaydet, kayıt, spielen, jouer, jugar, играть, 玩, プレイ
1. Close leftover windows first (old game copies, video players). Two games at once overheat a Pi.
2. Start the game as the desktop user, not root. Debian games live in /usr/games. Wait a few seconds and take a screenshot to confirm the window is really there.
3. Get into the actual game (create or pick a world). Menus are not gameplay.
4. Start the screen recording in the background BEFORE playing: ffmpeg -y -f x11grab -framerate 15 -video_size WxH -i :0 -t 40 raw.mp4 (as the desktop user; use the real screen size).
5. Play with screen control while it records: hold keys to move (w forward, a and d sideways, space jump), move the mouse to look around, click to dig or hit. A single key press barely moves; hold for 2 to 4 seconds.
6. Vary the action every few seconds so the clip is interesting: walk, turn, jump, break a block, place a block.
7. Wait for the recording to end, then check raw.mp4: duration with ffprobe and a few still frames, which must show the game, not the desktop.
8. Edit from raw.mp4 only: crop to 9:16 (crop=ih*9/16:ih,scale=720:1280), add music that fits the mood, H.264 yuv420p, save on the Desktop.
9. Verify the final file: length, motion, audible sound, then open it in a player.
Pitfalls: recording as root fails with Authorization required; a recording started after playing is empty; test patterns or drawn frames are fake and will be rejected; Escape releases the mouse from the game.
