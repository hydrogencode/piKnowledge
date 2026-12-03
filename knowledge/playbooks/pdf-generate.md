title: Create PDF documents from code
keywords: pdf oluştur, pdf yap, reportlab, rapor pdf, fatura, pdf generate
1. Simple route: write HTML or Markdown and convert (pandoc, or LibreOffice headless).
2. Fine control: reportlab (python3-reportlab) with Platypus paragraphs and tables.
3. Register a TTF font that has the needed letters (Turkish characters).
4. Render a page to PNG with pdftoppm and look at it before delivering.
Pitfalls: default fonts missing Turkish letters.
