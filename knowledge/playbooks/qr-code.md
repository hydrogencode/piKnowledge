title: Create and read QR codes
keywords: qr kod, qr code, karekod, qr oluştur, qr oku
1. Create with qrencode -o qr.png 'text' (apt qrencode) or the qrcode Python library.
2. Read with zbarimg file.png (apt zbar-tools).
3. Test the code by reading it back.
Pitfalls: too small or low contrast codes.
