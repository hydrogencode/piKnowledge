source: aac3b8324a6c
title: 小さなウェブアプリ（Flask）の構築と実行
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. インストール: sudo apt-get install -y python3-flask （または pip install flask を使用する venv）。
2. アプリを専用のフォルダーに配置する: app.py、HTML用の templates/、CSSおよびJS用の static/。
3. 他のデバイスからアクセスする必要がある場合は全インターフェースで実行する: app.run（ホストを全インターフェースに設定、ポート 5000）。長期間実行するものにはデバッグをオフにしておく。
4. ブラウザなしでテストする: python3 -c （app.test_client().get('/') を使用し、status_code 200 とテキストを確認する）。
5. 次に、デスクトップユーザーとして Chromium で開き、スクリーンショットを撮ってページが正しく表示されているか確認する。
6. タスク終了後も実行し続ける: WorkingDirectory と Restart=on-failure を設定した systemd サービスを使用する。
7. レコードが多い場合は、テキストファイルの代わりに SQLite（sqlite3 モジュール）にデータを保存する。
Pitfalls: ポートがすでに使用されている（ss -ltnp で確認する）、テンプレートが見つからない（フォルダー名の間違い）、コード変更後の再起動の忘れ。
