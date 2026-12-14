source: bb357ccf56ea
title: 将音频转录为文本文件
keywords: sesi yazıya, transcription, deşifre
1. 在 Pi 上使用 whisper.cpp 或 faster-whisper 配合小型模型；tiny 或 base 模型在实际应用中很实用。
2. 首先转换为 16 kHz 单声道 WAV。
3. 保存为文本，如果需要的话也保存为字幕 (srt)。
Pitfalls: 大型模型在 Pi 上运行太慢。
