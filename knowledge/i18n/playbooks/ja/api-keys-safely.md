source: b2dfdb024db4
title: コード内のAPIキーとパスワードの取り扱い
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. シークレットは環境変数、またはコードフォルダー外のモード600のファイルに保持してください。
2. 起動時に読み込み、決して出力しないでください。ログではマスクしてください。
3. シークレットファイルを .gitignore に追加してください。
4. キーが漏洩した場合は、ユーザーはそれを無効化し、新しいキーを作成する必要があります。
Pitfalls: スクリーンショット、ログ、または git 履歴内のキー。
