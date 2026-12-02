source: 92f8e9f5723e
title: 文档、电子表格和PDF
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOffice可以在不打开窗口的情况下进行转换：libreoffice --headless --convert-to pdf FILE.docx（也可以转换为docx、xlsx、odt）。
2. 使用Python创建文档：python3-docx用于Word，openpyxl用于Excel，reportlab用于PDF（apt软件包python3-docx, python3-openpyxl, python3-reportlab）。
3. 使用pdftotext (poppler-utils)读取PDF；使用pdfinfo检查页数。
4. 创建文档后，将其打开或将页面转换为图像 (pdftoppm -png -r 50) 并查看它以检查布局。
5. 以清晰的名称保存到桌面；如果用户需要阅读，请在最后为他们打开它。
Pitfalls: LibreOffice正在运行会阻止无头转换（请先关闭它）；某些语言缺少字体（安装fonts-dejavu或fonts-noto）。
