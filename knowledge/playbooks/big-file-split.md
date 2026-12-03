title: Split and join big files
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ then join with cat part_* > file.
2. Check the joined file's checksum.
Pitfalls: wrong order when joining.
