source: 959e7bac4f9f
title: Escribe y ejecuta un programa en Python
keywords: python, script, program yaz, kod yaz, python script, otomasyon, automation, bot, scraper
1. Coloca el programa en su propia carpeta con un nombre claro; escribe el código en un archivo, no lo metas todo en un largo python3 -c.
2. Dependencias: prefiere paquetes apt (python3-NAME). Si se necesita pip, crea un venv: python3 -m venv env, luego env/bin/pip install.
3. Ejecútalo una vez con una entrada pequeña y lee toda la salida; corrige los errores a partir de la traza (traceback) empezando por las últimas líneas.
4. Añade tiempos de espera (timeouts) a las llamadas de red y bloques try/except alrededor de las operaciones de archivos y red para que un fallo no tire todo abajo.
5. Ejecución prolongada: ejecútalo con python3 -u y guarda los registros (logs) en un archivo, o crea un servicio de systemd.
6. Muéstrale al usuario cómo volver a ejecutarlo (con un solo comando) en el resumen.
Pitfalls: pip install en el Python del sistema es rechazado en Bookworm; rutas relativas que fallan al iniciarse desde otra carpeta (usa rutas basadas en el archivo del script).
