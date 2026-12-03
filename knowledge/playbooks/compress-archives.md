title: Compress and extract files
keywords: zip, unzip, tar, sıkıştır, compress, arşivle, extract, aç, rar, 7z, gz, xz
1. Make a tar.gz: tar czf name.tar.gz FOLDER; extract: tar xzf name.tar.gz -C TARGET.
2. Zip for Windows users: zip -r name.zip FOLDER; unzip with unzip name.zip -d TARGET.
3. 7z archives: sudo apt install p7zip-full, then 7z x file.7z; RAR: unrar-free or 7z.
4. List contents before extracting: tar tzf, unzip -l, 7z l.
5. Check the archive type with file NAME when the extension is unclear.
Pitfalls: extracting into the current folder and scattering files; archives containing absolute paths or ../ entries.
