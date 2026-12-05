source: 47cd1718e097
title: 環境ファイルを使用してアプリを設定する
keywords: env dosyası, .env, environment file, uygulama ayarı
1. サービスによって読み取られるenvファイルに設定を保持します (EnvironmentFile=)。
2. シークレットを含むファイルにはモード600を設定します。
Pitfalls: envファイルをコミットしてしまうこと。
