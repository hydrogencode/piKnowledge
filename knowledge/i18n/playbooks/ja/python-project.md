source: 959e7bac4f9f
title: Pythonプログラムを作成して実行する
keywords: python, script, program yaz, kod yaz, python script, otomasyon, automation, bot, scraper
1. プログラムは分かりやすい名前の専用フォルダに配置し、コードはファイルに書き込んで、長大な python3 -c に詰め込まないでください。
2. 依存関係: aptパッケージ (python3-NAME) を優先してください。pipが必要な場合は venv を作成します (python3 -m venv env)。その後 env/bin/pip install を実行します。
3. 小さな入力で一度実行し、出力をすべて確認します。トレースバックのエラーを修正してください (最後の行から順に対応します)。
4. ネットワーク呼び出しにはタイムアウトを追加し、ファイルやネットワークの処理の周囲には try/except を記述して、1つの障害で全体がクラッシュしないようにします。
5. 長時間実行する場合: python3 -u で実行してファイルにログを記録するか、systemdサービスを作成します。
6. サマリーで、もう一度実行する方法 (1つのコマンド) をユーザーに示します。
Pitfalls: BookwormではシステムPythonへの pip install は拒否されます。別のフォルダから起動したときに壊れる相対パス (スクリプトファイル基準のパスを使用してください) に注意してください。
