source: b1bdd706069a
title: 大きなファイルを分割および結合する
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ を実行し、cat part_* > file で結合します。
2. 結合されたファイルのチェックサムを確認します。
Pitfalls: 結合時に順序が間違っている。
