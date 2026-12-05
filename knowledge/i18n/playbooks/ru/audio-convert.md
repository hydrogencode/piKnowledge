source: ac33bdb5efbd
title: Конвертация аудиофайлов
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLAC — это формат без потерь; Opus — компактный и хороший для голоса.
2. Пакетная конвертация с помощью цикла по файлам.
3. Проверка с помощью ffprobe.
Ловушки: многократное конвертирование из формата с потерями в формат с потерями.
