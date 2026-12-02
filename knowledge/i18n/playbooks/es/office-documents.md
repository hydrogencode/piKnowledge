source: 92f8e9f5723e
título: Documentos, hojas de cálculo y PDFs
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice puede convertir sin abrir una ventana: libreoffice --headless --convert-to pdf FILE.docx (también a docx, xlsx, odt).
2. Crea documentos desde Python: python3-docx para Word, openpyxl para Excel, reportlab para PDF (paquetes apt python3-docx, python3-openpyxl, python3-reportlab).
3. Lee PDFs con pdftotext (poppler-utils); verifica el número de páginas con pdfinfo.
4. Después de crear un documento, ábrelo o convierte una página a una imagen (pdftoppm -png -r 50) y mírala para comprobar el diseño.
5. Guárdalo en el Escritorio con un nombre claro; ábrelo para el usuario al final si lo va a leer.
Dificultades: LibreOffice ejecutándose bloquea la conversión headless (ciérralo primero); faltan fuentes para algunos idiomas (instala fonts-dejavu o fonts-noto).
