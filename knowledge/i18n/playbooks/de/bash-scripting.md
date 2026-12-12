source: 841eba0aaa27
title: Zuverlässige Bash-Skripte schreiben
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. Beginne mit einem Bash-Shebang und setze set -euo pipefail.
2. Setze Variablen in Anführungszeichen, verwende Funktionen und prüfe benötigte Befehle mit command -v.
3. Verwende mktemp für temporäre Dateien und trap, um sie aufzuräumen.
4. Führe shellcheck auf dem Skript aus (apt shellcheck).
5. Protokolliere, was das Skript tut, damit Probleme gefunden werden können.
Fallen: nicht in Anführungszeichen gesetzte Variablen; Parsen der ls-Ausgabe.
