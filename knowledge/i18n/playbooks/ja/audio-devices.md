source: 05e32aeb9b53
title: サウンド出力、音量、Bluetoothオーディオ
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. wpctl status (PipeWire, 新しいPi OS) または aplay -l で出力をリスト表示し、wpctl set-default ID でデフォルトのシンクを設定します。
2. 音量: wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) または amixer set Master 70%。
3. サウンドテスト: speaker-test -t wav -c 2 -l 1、または ffplay -nodisp -autoexit file.mp3 でファイルを再生します。
4. Bluetoothスピーカー: bluetoothctl を実行し、scan on、pair ADDRESS、connect ADDRESS、trust ADDRESS を行います。先にスピーカーをペアリングモードにしてください。
5. マイクからの録音: arecord -d 5 -f cd test.wav を実行し、再生して確認します。
6. オーディオコマンドはデスクトップユーザーとして実行してください。サウンドサーバーはrootではなくユーザーセッションに属しています。
Pitfalls: サウンドがジャックではなくHDMIに出力される、rootがユーザーのPipeWireにアクセスできない、Bluetoothデバイスが信頼されていないため再接続されない。
