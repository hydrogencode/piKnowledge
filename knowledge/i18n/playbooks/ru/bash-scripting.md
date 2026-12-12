source: 841eba0aaa27
title: Пишите надежные bash-скрипты
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. Начните с bash shebang и установите set -euo pipefail.
2. Используйте кавычки для переменных, функции и проверяйте наличие команд с помощью command -v.
3. Используйте mktemp для временных файлов и trap для их удаления.
4. Запустите shellcheck для проверки скрипта (apt shellcheck).
5. Логируйте действия скрипта, чтобы можно было найти проблемы.
Pitfalls: переменные без кавычек; парсинг вывода ls.
