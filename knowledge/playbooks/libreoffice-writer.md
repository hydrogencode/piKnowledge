title: Write documents with LibreOffice Writer
keywords: libreoffice writer, word belgesi, docx yaz, doküman, mektup, dilekçe, ödev yaz
1. For generated documents, write with python-docx or ODT, or convert Markdown with pandoc; open in Writer to check.
2. To edit in the GUI: Start it as the desktop user (DISPLAY=:0) and confirm with a screenshot.
3. Use headings and styles instead of manual bold lines; add page numbers for long documents.
4. Export PDF with libreoffice --headless --convert-to pdf FILE when a PDF is wanted.
Pitfalls: fonts missing Turkish letters; conversion blocked while Writer is open.
