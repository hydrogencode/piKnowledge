source: a10f0dca3e14
title: 画像: 作成、編集、変換
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. 描画、トリミング、テキストには Pillow (python3-pil) を使用し、コマンドラインでの素早い編集には ImageMagick (convert または magick) を使用します。
2. トリミングや位置の調整が画像内に収まるよう、最初にサイズを確認してください (identify FILE または Image.open().size)。
3. アスペクト比を維持したままサイズを変更します。サムネイルの場合、1280x720 が一般的な YouTube のサイズです。
4. 画像上のテキスト: 本物の TTF フォントファイルを使用し、十分なコントラストを持たせます (明るいテキストの背景にアウトラインや暗いボックスを配置します)。
5. 完了と伝える前に、結果を確認してください (画像を表示します)。
落とし穴: ImageMagick の import コマンドはスクリーンショットを撮影するため、ディスプレイがないとフリーズすることがあります。また、非常に大きな画像は Raspberry Pi 上で多くのメモリを消費します。
