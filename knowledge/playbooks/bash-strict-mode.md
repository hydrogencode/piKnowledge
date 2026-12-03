title: Catch script bugs early with bash strict mode
keywords: set euo pipefail, bash strict mode, script hata yakalama, guvenli bash script
1. Add set -euo pipefail at the top of a bash script.
2. -e stops the script on any command that fails instead of continuing silently.
3. -u stops it when an unset variable is referenced, catching typos in variable names.
4. -o pipefail makes a pipeline fail if any command in it fails, not just the last one.
Pitfalls: some commands are expected to return non-zero in normal use; wrap those calls so they don't trigger an unwanted exit.
