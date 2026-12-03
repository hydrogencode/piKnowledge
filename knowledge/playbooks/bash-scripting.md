title: Write reliable bash scripts
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. Start with a bash shebang and set -euo pipefail.
2. Quote variables, use functions, and check required commands with command -v.
3. Use mktemp for temporary files and trap to clean them up.
4. Run shellcheck on the script (apt shellcheck).
5. Log what the script does so problems can be found.
Pitfalls: unquoted variables; parsing ls output.
