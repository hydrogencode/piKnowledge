title: Merge or split PDFs
keywords: pdf birleştir, pdf böl, sayfa ayır
1. qpdf --empty --pages a.pdf b.pdf -- out.pdf merges; qpdf in.pdf --pages . 1-3 -- part.pdf extracts pages.
2. pdfunite and pdfseparate are simpler alternatives.
Pitfalls: encrypted PDFs.
