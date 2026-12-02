source: 92f8e9f5723e
title: Belgeler, elektronik tablolar ve PDF'ler
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice bir pencere açmadan dönüştürme yapabilir: libreoffice --headless --convert-to pdf FILE.docx (ayrıca docx, xlsx, odt formatlarına da).
2. Python ile belge oluşturun: Word için python3-docx, Excel için openpyxl, PDF için reportlab (apt paketleri python3-docx, python3-openpyxl, python3-reportlab).
3. PDF'leri pdftotext (poppler-utils) ile okuyun; sayfa sayısını pdfinfo ile kontrol edin.
4. Bir belge oluşturduktan sonra onu açın veya bir sayfasını resme dönüştürüp (pdftoppm -png -r 50) düzenini kontrol etmek için inceleyin.
5. Masaüstüne net bir isimle kaydedin; kullanıcı okuyacaksa sonunda onun için açın.
Pitfalls: LibreOffice'in halihazırda çalışıyor olması başsız (headless) dönüştürmeyi engeller (önce kapatın); bazı diller için yazı tipleri eksik olabilir (fonts-dejavu veya fonts-noto yükleyin).
