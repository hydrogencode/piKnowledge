title: Make a short video (YouTube Short, Reels, TikTok)
keywords: video, short, shorts, reels, tiktok, clip, montage, edit video, video yap, video oluştur, kısa video, montaj, klip, vertical, dikey, видео, 视频, 動画, vidéo, vídeo
1. Decide the content first: what is shown, how long (15 to 60 seconds), which mood. Write a short plan.
2. Get real footage: a screen recording, camera clips, or real images. Never use test patterns or random colored frames as content.
3. Vertical format is 1080x1920 or 720x1280 (9:16). From 16:9 footage use crop=ih*9/16:ih,scale=720:1280.
4. Music: use a real music file that matches the mood of the content (calm, energetic, epic), not the title. A pure sine tone is not music. Loop it with -stream_loop -1 and end with -shortest. Fade in and out.
5. Voice (optional): espeak-ng or a TTS tool makes a WAV; keep music at about 20 percent volume under the voice with amix.
6. Text (optional): drawtext with an explicit fontfile, large and inside the safe middle area.
7. Export: -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart.
8. Check before saying done: ffprobe duration, volumedetect (mean_volume far above -90 dB), a few still frames look right, no fast flashing (no more than 3 flashes per second).
9. Save to the user's Desktop with a clear name and open it in a player.
Pitfalls: silent audio track; frozen picture; flashing colors; wrong aspect ratio; a file that exists but is a few bytes.
