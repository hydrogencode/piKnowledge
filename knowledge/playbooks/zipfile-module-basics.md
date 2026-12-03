title: Create and extract zip files with Python's zipfile module
keywords: python zipfile modulu, zip arsivi olusturma, zip acma python, arsiv islemleri
1. Import zipfile and open a new archive in write mode to add files to it.
2. Use the write method to add individual files, or writestr for in-memory content.
3. Open an existing archive in read mode and use extractall to unpack it.
4. Check namelist on the archive to see its contents before extracting.
Pitfalls: extracting an untrusted zip file without checking its contents first can overwrite unexpected files on disk.
