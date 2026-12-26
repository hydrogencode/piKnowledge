source: eee2a98f8ea9
title: Music, sound effects and voice
keywords: music, müzik, şarkı, sound, ses, audio, mp3, ncs, background music, arka plan müziği, tts, seslendirme, voice, podcast
1. For background music use real music files: royalty-free libraries such as NCS (NoCopyrightSounds) or other free-license music, downloaded from their official pages; mention the source and license in the summary.
2. Choose by the mood of the content (calm, happy, energetic, epic, sad), not by the words in the title.
3. Generated tones (sine waves) are only for tests or alarms, never as music.
4. Check sound with ffmpeg volumedetect: mean_volume near -90 dB means silent.
5. Mix voice and music with amix, music at about 0.15 to 0.25 volume; normalize with loudnorm.
6. Offline voice: espeak-ng -v LANG -w out.wav "text"; slower speech with -s 140 is easier to understand.
Pitfalls: copyrighted songs from random sites; clipping (too loud, distorted); music longer than the video without -shortest.
