title: Read text from images (OCR)
keywords: ocr, resimden yazı, metin tanıma, tesseract, taranmış belge, scan to text
1. Install tesseract-ocr and the language data (tesseract-ocr-tur for Turkish).
2. Run tesseract image.png out -l tur+eng.
3. Improve results by scaling up and converting to grayscale with good contrast.
4. For PDFs, convert pages to images first (pdftoppm) or use ocrmypdf.
Pitfalls: wrong language data.
