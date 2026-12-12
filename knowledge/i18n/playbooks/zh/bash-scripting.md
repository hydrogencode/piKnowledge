source: 841eba0aaa27
title: 编写可靠的 bash 脚本
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. 以 bash shebang 开头并设置 set -euo pipefail。
2. 给变量加引号，使用函数，并使用 command -v 检查所需的命令。
3. 使用 mktemp 创建临时文件，并使用 trap 进行清理。
4. 在脚本上运行 shellcheck (apt shellcheck)。
5. 记录脚本的操作以便发现问题。
Pitfalls: 未加引号的变量；解析 ls 的输出。
