title: Work with zip files in Python
keywords: zip python, arşiv python, zipfile
1. zipfile.ZipFile(path).extractall(dest) after checking names do not contain '..'.
2. shutil.make_archive makes zips of folders.
Pitfalls: path traversal in untrusted zips.
