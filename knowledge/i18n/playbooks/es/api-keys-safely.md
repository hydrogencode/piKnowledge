source: b2dfdb024db4
título: Manejar claves de API y contraseñas en el código
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. Mantenga los secretos en variables de entorno o en un archivo con modo 600, fuera de la carpeta del código.
2. Cárguelos al inicio y nunca los imprima; ocúltelos en los registros.
3. Agregue el archivo de secretos a .gitignore.
4. Si una clave se filtra, el usuario debe revocarla y crear una nueva.
Errores comunes: claves en capturas de pantalla, registros o historial de git.
