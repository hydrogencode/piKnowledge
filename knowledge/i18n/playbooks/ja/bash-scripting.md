source: 841eba0aaa27
title: 信頼性の高いbashスクリプトを書く
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. bashのshebangで始め、set -euo pipefailを設定します。
2. 変数をクォートし、関数を使用し、command -vで必要なコマンドを確認します。
3. 一時ファイルにはmktempを使用し、trapでそれらをクリーンアップします。
4. スクリプトに対してshellcheckを実行します (apt shellcheck)。
5. 問題を見つけられるように、スクリプトの動作をログに記録します。
Pitfalls: クォートされていない変数、ls出力の解析。
