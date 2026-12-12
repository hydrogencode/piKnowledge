source: 841eba0aaa27
título: Escribe scripts de bash fiables
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. Empieza con un shebang de bash y establece set -euo pipefail.
2. Pon comillas en las variables, usa funciones y verifica los comandos requeridos con command -v.
3. Usa mktemp para archivos temporales y trap para limpiarlos.
4. Ejecuta shellcheck en el script (apt shellcheck).
5. Registra lo que hace el script para que se puedan encontrar los problemas.
Errores comunes: variables sin comillas; analizar la salida de ls.
