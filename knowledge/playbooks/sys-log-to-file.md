title: Save a program's output to a log
keywords: çıktıyı dosyaya kaydet, log tut
1. cmd >> file.log 2>&1 or StandardOutput=append in a service; rotate big logs.
Pitfalls: logs filling the disk.
