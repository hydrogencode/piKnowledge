source: 49d00160f299
title: Realiza copias de seguridad y mantén ordenadas las copias antiguas
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. Copia con rsync -a --delete SOURCE/ DEST/ para un espejo, o crea archivos con fecha: tar czf backup-$(date +%F).tar.gz FOLDER.
2. Almacena las copias de seguridad en otro disco u otro ordenador; una copia en la misma tarjeta SD se pierde con ella.
3. Elimina archivos antiguos por antigüedad con find DEST -name 'backup-*.tar.gz' -mtime +7 -delete (comprueba primero el comando find sin -delete).
4. Ejecútalo cada noche con un temporizador de systemd (consulta la guía de tareas programadas).
5. Prueba una restauración una vez: descomprime un archivo en una carpeta temporal y compara algunos archivos.
Pitfalls: una barra diagonal final faltante en rsync copia la carpeta dentro de sí misma; llenar el disco; hacer una copia de seguridad de la carpeta de copia de seguridad dentro de sí misma.
