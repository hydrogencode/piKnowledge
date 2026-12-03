title: Verify a file transfer with sha256sum
keywords: sha256sum dogrulama, dosya transferi kontrolu, checksum karsilastirma, bozuk kopya tespiti
1. Run sha256sum on the original file before transferring it and note the resulting hash.
2. Transfer the file to its destination using whatever method is convenient.
3. Run sha256sum on the copy and compare the hash to the original.
4. A mismatch means the file was corrupted or incomplete during transfer and should be copied again.
Pitfalls: comparing hashes computed with different algorithms, like sha256 against md5, will never match even for an identical file.
