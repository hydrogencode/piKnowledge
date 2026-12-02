source: 92f8e9f5723e
title: Dokumente, Tabellenkalkulationen und PDFs
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice kann ohne Fenster konvertieren: libreoffice --headless --convert-to pdf FILE.docx (auch zu docx, xlsx, odt).
2. Erstellen Sie Dokumente mit Python: python3-docx für Word, openpyxl für Excel, reportlab für PDF (apt-Pakete python3-docx, python3-openpyxl, python3-reportlab).
3. Lesen Sie PDFs mit pdftotext (poppler-utils); prüfen Sie die Seitenzahl mit pdfinfo.
4. Öffnen Sie nach dem Erstellen eines Dokuments dieses oder konvertieren Sie eine Seite in ein Bild (pdftoppm -png -r 50) und betrachten Sie es, um das Layout zu prüfen.
5. Speichern Sie es mit einem klaren Namen auf dem Desktop; öffnen Sie es am Ende für den Benutzer, falls dieser es lesen soll.
Pitfalls: Ein bereits laufendes LibreOffice blockiert die Headless-Konvertierung (zuerst schließen); bei einigen Sprachen fehlen Schriftarten (installieren Sie fonts-dejavu oder fonts-noto).
