source: 92f8e9f5723e
title: Документы, таблицы и PDF
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice может конвертировать без открытия окна: libreoffice --headless --convert-to pdf FILE.docx (также в docx, xlsx, odt).
2. Создавайте документы из Python: python3-docx для Word, openpyxl для Excel, reportlab для PDF (пакеты apt python3-docx, python3-openpyxl, python3-reportlab).
3. Читайте PDF с помощью pdftotext (poppler-utils); проверяйте количество страниц с помощью pdfinfo.
4. После создания документа откройте его или конвертируйте страницу в изображение (pdftoppm -png -r 50) и посмотрите на него, чтобы проверить макет.
5. Сохраните на Рабочий стол с понятным именем; откройте его для пользователя в конце, если он будет его читать.
Pitfalls: LibreOffice уже запущен и блокирует конвертацию без графического интерфейса (сначала закройте его); отсутствуют шрифты для некоторых языков (установите fonts-dejavu или fonts-noto).
