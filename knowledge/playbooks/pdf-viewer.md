title: Open and work with PDFs
keywords: pdf aç, pdf görüntüle, pdf viewer, pdf birleştir, pdf böl, merge pdf
1. Open with the default viewer (qpdfview or evince) as the desktop user.
2. Merge: pdfunite a.pdf b.pdf out.pdf; split pages: pdfseparate (poppler-utils) or qpdf --pages.
3. Compress with the gs command (Ghost Script) using its ebook quality setting.
Pitfalls: losing form fields when converting.
