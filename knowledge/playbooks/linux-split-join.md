title: Split big files and join them
keywords: dosya böl, parçala birleştir, split
1. split -b 100M file part_; join with cat part_* > file (copy /b on Windows).
2. Check with sha256sum after joining.
Pitfalls: wrong order when joining.
