source: de67aa374cad
title: Organizar, buscar y limpiar archivos
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. Mira antes de cambiar: lista lo que hay (ls -la, find DIR -maxdepth 2, du -sh *) y muestra el plan para muchos cambios.
2. Mueve a carpetas por tipo o fecha con un script corto; imprime lo que hará primero (simulación), luego ejecútalo.
3. Nunca elimines los archivos del usuario sin que se te pida; mueve los archivos dudosos a una carpeta llamada to-delete en su lugar.
4. Encuentra duplicados por suma de verificación (sha256sum) en lugar de por nombre.
5. Cambia nombres en masa con cuidado: mantén las extensiones, evita sobrescribir (mv -n).
6. Resume lo que cambió (conteos y carpetas) al final.
Pitfalls: espacios en nombres de archivos; archivos ocultos; sobrescritura de archivos con el mismo nombre.
