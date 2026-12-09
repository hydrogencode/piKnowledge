source: 2174d1798241
title: Raspberry PiでのMinetest (Luanti)
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. インストール: sudo apt-get install -y minetest (バイナリは /usr/games/minetest です。rootのPATHには /usr/games が含まれていない場合があります)。
2. ウィンドウを表示させるためにデスクトップユーザーとして起動します: minetest &。またはワールドへ直接移動します: minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game。
3. debug.txtに書き込めない（Permission denied）と表示される場合、~/.minetestが以前のroot実行によりroot所有になっています。chownでユーザーに所有権を戻してください。
4. 起動直後のセグメンテーション違反は、通常ディスプレイなしでrootとして起動したか、GPUドライバーの失敗を意味します。DISPLAY=:0 を指定してユーザーとして起動してください。
5. 操作方法: w a s d 移動（キーを押し続ける）、space ジャンプ、マウス 視点移動、左クリック 掘る、右クリック 置く、i インベントリ、Escape メニューとマウスの解放、F5 カメラ視点。
6. Piでの速度設定: メニュー内で描画距離を下げ、スムーズライティングとシェーダーをオフにしてください。
7. 終了するには、Escapeキーを押してからExit to OSを選択し、ワールドを保存してください。
