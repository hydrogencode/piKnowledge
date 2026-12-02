source: 92f8e9f5723e
titre: Documents, feuilles de calcul et PDF
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice peut convertir sans ouvrir de fenêtre : libreoffice --headless --convert-to pdf FILE.docx (également vers docx, xlsx, odt).
2. Créez des documents depuis Python : python3-docx pour Word, openpyxl pour Excel, reportlab pour PDF (paquets apt python3-docx, python3-openpyxl, python3-reportlab).
3. Lisez les PDF avec pdftotext (poppler-utils) ; vérifiez le nombre de pages avec pdfinfo.
4. Après avoir créé un document, ouvrez-le ou convertissez une page en image (pdftoppm -png -r 50) et regardez-la pour vérifier la mise en page.
5. Enregistrez sur le bureau avec un nom clair ; ouvrez-le pour l'utilisateur à la fin s'il doit le lire.
Pièges : LibreOffice déjà en cours d'exécution bloque la conversion headless (fermez-le d'abord) ; polices manquantes pour certaines langues (installez fonts-dejavu ou fonts-noto).
