title: Read or remove photo metadata
keywords: exif, metadata, fotoğraf bilgisi, konum bilgisi sil, gps exif
1. Read with exiftool photo.jpg (apt libimage-exiftool-perl).
2. Remove all metadata before sharing: exiftool -all= photo.jpg (keeps a backup copy).
3. Location data in photos can reveal where the user lives.
Pitfalls: sharing photos with GPS data.
