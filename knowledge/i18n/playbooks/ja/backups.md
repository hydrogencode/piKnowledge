source: 49d00160f299
title: ファイルをバックアップし、古いバックアップを整理する
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. ミラーリングには rsync -a --delete SOURCE/ DEST/ を使用するか、日付付きアーカイブを作成します: tar czf backup-$(date +%F).tar.gz FOLDER
2. バックアップは別のディスクや別のコンピュータに保存してください。同じSDカード上のバックアップは、カードが破損すると失われます。
3. 古いアーカイブを期間で削除するには find DEST -name 'backup-*.tar.gz' -mtime +7 -delete を使用します（先に -delete なしで find コマンドを確認してください）。
4. systemd タイマーを使用して毎晩実行します（スケジュールジョブのガイドを参照）。
5. 一度リストアをテストしてください：アーカイブを一時フォルダに展開し、いくつかのファイルを比較します。
Pitfalls: rsync で末尾のスラッシュが欠けているとフォルダが自分自身の中にコピーされる、ディスクが一杯になる、バックアップフォルダ自体をバックアップしてしまう。
