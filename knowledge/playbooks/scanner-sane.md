title: Scan documents
keywords: tarayıcı, scanner, tara, scan document, sane, belge tara
1. Install sane-utils; find the scanner with scanimage -L.
2. Scan: scanimage --format=png --resolution 300 > scan.png.
3. Make a PDF with img2pdf or convert; OCR with ocrmypdf.
Pitfalls: permissions for USB scanners (scanner group).
