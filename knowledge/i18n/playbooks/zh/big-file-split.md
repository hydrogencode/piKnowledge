source: b1bdd706069a
title: 拆分和合并大文件
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. 使用 split -b 19M file part_ 命令进行拆分，然后使用 cat part_* > file 命令进行合并。
2. 检查合并后文件的校验和。
Pitfalls: 合并时顺序错误。
