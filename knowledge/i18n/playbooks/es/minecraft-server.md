source: 1f434370b523
title: Ejecutar un servidor de Minecraft Java en una Raspberry Pi
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Instalar Java 21: sudo apt-get install -y openjdk-21-jre-headless; verificar con java -version.
2. Crear una carpeta (por ejemplo ~/mcserver) y obtener el archivo jar del servidor desde las descargas oficiales de Paper (o el archivo jar oficial de vanilla). Verificar el archivo con file NAME; debe ser un archivo Java, no HTML.
3. Primer inicio: java -Xms1G -Xmx2G -jar server.jar --nogui. Se detendrá y escribirá eula.txt. El usuario debe aceptar el EULA; establecer eula=true solo cuando el usuario esté de acuerdo.
4. Ajustes en server.properties: view-distance de 6 a 8 y simulation-distance de 4 a 6 en una Pi; online-mode=true mantiene las cuentas verificadas.
5. Ejecutarlo como un servicio de systemd con Restart=on-failure y WorkingDirectory configurado, para que inicie después del arranque; leer errores con journalctl -u NAME.
6. Plugins (Paper): colocar archivos .jar en plugins/ y reiniciar; revisar el registro en busca de errores.
7. Los jugadores en la misma red se unen con la dirección local de la Pi y el puerto 25565; acceder desde internet requiere reenvío de puertos o un túnel.
Dificultades: quedarse sin memoria (-Xmx demasiado alto para la RAM de la Pi); corrupción del mundo al matar el servidor (usar el comando stop); fuente de alimentación débil bajo carga.
