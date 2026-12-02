title: Documents, spreadsheets and PDFs
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice can convert without opening a window: libreoffice --headless --convert-to pdf FILE.docx (also to docx, xlsx, odt).
2. Make documents from Python: python3-docx for Word, openpyxl for Excel, reportlab for PDF (apt packages python3-docx, python3-openpyxl, python3-reportlab).
3. Read PDFs with pdftotext (poppler-utils); check page count with pdfinfo.
4. After creating a document, open it or convert a page to an image (pdftoppm -png -r 50) and look at it to check the layout.
5. Save to the Desktop with a clear name; open it for the user at the end if they will read it.
Pitfalls: LibreOffice already running blocks headless conversion (close it first); fonts missing for some languages (install fonts-dejavu or fonts-noto).
