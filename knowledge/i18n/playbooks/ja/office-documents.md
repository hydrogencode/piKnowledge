source: 92f8e9f5723e
title: ドキュメント、スプレッドシート、PDF
keywords: pdf, docx, word, excel, xlsx, libreoffice, belge, doküman, tablo, rapor, report, spreadsheet, presentation, sunum, convert, dönüştür
1. LibreOfficeはウィンドウを開かずに変換できます: libreoffice --headless --convert-to pdf FILE.docx (docx、xlsx、odtにも対応)。
2. Pythonからドキュメントを作成する: Wordにはpython3-docx、Excelにはopenpyxl、PDFにはreportlabを使用します (aptパッケージ: python3-docx、python3-openpyxl、python3-reportlab)。
3. pdftotext (poppler-utils) でPDFを読み込みます。pdfinfoでページ数を確認します。
4. ドキュメントを作成したら、それを開くか、ページを画像に変換して (pdftoppm -png -r 50) レイアウトを確認します。
5. 分かりやすい名前を付けてデスクトップに保存します。ユーザーが読む場合は、最後にファイルを開いてあげてください。
Pitfalls: LibreOfficeがすでに実行されているとヘッドレス変換がブロックされます (最初に閉じてください)。一部の言語ではフォントが不足します (fonts-dejavuまたはfonts-notoをインストールしてください)。
