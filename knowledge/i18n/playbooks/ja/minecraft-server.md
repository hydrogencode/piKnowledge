source: 1f434370b523
title: Raspberry PiでMinecraft Javaサーバーを実行する
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Java 21をインストールします: sudo apt-get install -y openjdk-21-jre-headless; java -versionで確認します。
2. フォルダーを作成し（例: ~/mcserver）、公式のPaperダウンロード（または公式のバニラサーバーjar）からサーバーjarを取得します。file NAMEでファイルを確認してください。HTMLではなくJavaアーカイブである必要があります。
3. 初回起動: java -Xms1G -Xmx2G -jar server.jar --nogui。停止してeula.txtが書き込まれます。ユーザーはEULAに同意する必要があり、同意した場合のみeula=trueに設定してください。
4. server.propertiesの設定: Piではview-distanceを6から8に、simulation-distanceを4から6に設定します。online-mode=trueでアカウントの検証を維持します。
5. Restart=on-failureとWorkingDirectoryを設定したsystemdサービスとして実行し、起動後に開始するようにします。エラーはjournalctl -u NAMEで確認します。
6. プラグイン（Paper）: .jarファイルをplugins/に入れ、再起動します。ログでエラーを確認してください。
7. 同じネットワーク上のプレイヤーは、Piのローカルアドレスとポート25565で参加します。インターネットから接続するにはポート転送またはトンネルが必要です。
Pitfalls: メモリ不足（PiのRAMに対して-Xmxが高すぎる）、サーバーを強制終了することによるワールドの破損（stopコマンドを使用してください）、負荷時の電源供給不足。
