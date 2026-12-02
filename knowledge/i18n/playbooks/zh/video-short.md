source: 1f2f493f2836
title: Make a short video (YouTube Short, Reels, TikTok)
keywords: video, short, shorts, reels, tiktok, clip, montage, edit video, video yap, video oluştur, kısa video, montaj, klip, vertical, dikey, видео, 视频, 動画, vidéo, vídeo
1. 首先决定内容：展示什么、时长（15到60秒）、什么情绪。写一个简短的计划。
2. 获取真实素材：屏幕录制、相机剪辑或真实图片。切勿使用测试图案或随机彩色帧作为内容。
3. 竖屏格式为 1080x1920 或 720x1280 (9:16)。从 16:9 素材使用 crop=ih*9/16:ih,scale=720:1280。
4. 音乐：使用符合内容情绪（平静、动感、史诗）的真实音乐文件，而不是标题。纯正弦音不是音乐。用 -stream_loop -1 循环播放并用 -shortest 结束。淡入淡出。
5. 语音（可选）：espeak-ng 或 TTS 工具制作 WAV；使用 amix 将音乐音量保持在语音下方的百分之二十左右。
6. 文字（可选）：使用带有显式 fontfile 的 drawtext，大号字体并位于安全的中部区域。
7. 导出：-c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart。
8. 完成前检查：ffprobe 时长、volumedetect（mean_volume 远高于 -90 dB）、几个静态帧看起来正常、没有快速闪烁（每秒闪烁不超过 3 次）。
9. 保存到用户的 Desktop 并起一个清晰的名字，然后在播放器中打开它。
陷阱：静音轨道；画面卡住；闪烁的颜色；纵横比错误；存在但只有几个字节的文件。
