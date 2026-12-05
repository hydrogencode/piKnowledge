source: 95f0b5a4f1f8
タイトル: 壊れたパッケージの修復
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. sudo dpkg --configure -a を実行し、次に sudo apt-get -f install を実行します。
2. エラーに表示される正確なパッケージ名を確認してください。保留中または競合しているパッケージが表示されます。
3. 書き込みに失敗する場合は、ディスク容量を解放してください。
4. 他のディストリビューションのパッケージを混在させないでください。
落とし穴: Raspberry Pi OSにUbuntuのPPAを追加すること。
