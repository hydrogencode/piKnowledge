source: 73b0a92134d1
title: Buscar información en la web e informar sobre ella
keywords: bul, araştır, search, find out, look up, research, haber, news, hava durumu, weather, vikipedi, wikipedia, fiyat, price, döviz, exchange rate, güncel, latest, kimdir, internetten
1. Prefiere primero una ruta de texto rápido: curl -fsSL con un tiempo de espera a una API o página oficial, luego lee el texto (python con análisis html, o w3m -dump si está instalado).
2. Usa el navegador solo cuando la página necesite JavaScript, un inicio de sesión o el usuario quiera verla en pantalla.
3. Lee la fuente real; nunca respondas de memoria cuando la tarea solicite información actual (clima, precios, noticias, versiones).
4. Cita los números exactamente como los proporciona la fuente, con las unidades y la hora a la que se refieren.
5. Da la respuesta en el idioma del usuario, breve, con el nombre de la fuente; guárdala en un archivo solo si se solicita.
6. Si un sitio muestra un CAPTCHA o bloquea el acceso automatizado, prueba con otra fuente oficial; pregunta al usuario solo si no hay ninguna.
Pitfalls: páginas almacenadas en caché o antiguas; un muro de inicio de sesión confundido con contenido; mezclar fechas y zonas horarias.
