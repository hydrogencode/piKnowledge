source: 5e72a2719414
title: 小さなプレイ可能なゲームを作る
keywords: oyun yap, make a game, yılan, snake, tetris, pong, flappy, platform oyunu, pygame, oyun yaz, game, mini oyun
1. デスクトップゲームにはpygame (python3-pygame)を使用し、ブラウザゲームにはcanvasとJavaScriptを含む1つのHTMLファイルを使用します。
2. ループをシンプルに保つ: イベント処理、更新、描画、clock.tick(60)。スコアと、再開機能付きの明確なゲームオーバー画面を表示します。
3. 操作方法は画面に表示する必要があります（矢印キー、スペース）。小さなウィンドウ（800x600）から始めます。
4. ウィンドウが表示されるようにデスクトップユーザーとして実行し、本当に実行されていることを確認するためにスクリーンショットを撮ります。
5. プレイ可能だと言う前に、画面制御（キーを押し続ける）で数秒間プレイしてテストします。
6. ユーザーが見つけられる場所に保存し、起動方法を伝えます。
Pitfalls: ゲームは実行されるがウィンドウがno screen上でrootとして開いた; clock.tickなしでは速すぎる; 最初の衝突でクラッシュする。
