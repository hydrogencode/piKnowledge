source: de67aa374cad
title: Dateien organisieren, finden und bereinigen
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. Erst schauen, dann ändern: Listen Sie auf, was vorhanden ist (ls -la, find DIR -maxdepth 2, du -sh *) und zeigen Sie den Plan für viele Änderungen an.
2. Verschieben Sie Dateien mit einem kurzen Skript nach Typ oder Datum in Ordner; geben Sie zuerst aus, was getan wird (Testlauf), und führen Sie es dann aus.
3. Löschen Sie niemals Benutzerdateien ohne Aufforderung; verschieben Sie zweifelhafte Dateien stattdessen in einen Ordner namens to-delete.
4. Finden Sie Duplikate anhand der Prüfsumme (sha256sum) und nicht anhand des Namens.
5. Benennen Sie Dateien vorsichtig in Massen um: Behalten Sie Erweiterungen bei und vermeiden Sie das Überschreiben (mv -n).
6. Fassen Sie am Ende zusammen, was sich geändert hat (Anzahl und Ordner).
Fallstricke: Leerzeichen in Dateinamen; versteckte Dateien; Überschreiben von Dateien mit demselben Namen.
