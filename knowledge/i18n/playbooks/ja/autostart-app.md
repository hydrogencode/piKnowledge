source: 0171a2a4d4be
タイトル: ログイン後にプログラムを自動的に開始する
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. GUIプログラム: .config内のユーザーのautostartフォルダーに.desktopファイルを作成します。
2. バックグラウンドプログラム: 代わりにsystemdサービスを使用します。
3. ログアウトして再ログインするか、再起動してテストします（先にユーザーに確認してください）。
落とし穴: GUIアプリをrootサービスに入れること。
