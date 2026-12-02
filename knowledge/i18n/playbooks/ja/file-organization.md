source: de67aa374cad
title: ファイルの整理、検索、クリーンアップ
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. 変更前に確認：何があるかリストアップし (ls -la, find DIR -maxdepth 2, du -sh *)、多くの変更を行う前に計画を表示してください。
2. 短いスクリプトを使用して、種類や日付ごとにフォルダへ移動してください。最初に何を行うかを表示し (ドライラン)、その後に実行してください。
3. ユーザーの許可なくファイルを削除しないでください。疑わしいファイルは to-delete という名前のフォルダに移動してください。
4. 重複ファイルは名前ではなくチェックサム (sha256sum) で検索してください。
5. 一括リネームは慎重に行ってください：拡張子を保持し、上書きを避けてください (mv -n)。
6. 最後に何が変更されたか (数とフォルダ) を要約してください。
Pitfalls: ファイル名のスペース、隠しファイル、同じ名前のファイルによる上書き。
