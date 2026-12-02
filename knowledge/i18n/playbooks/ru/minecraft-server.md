source: 1f434370b523
title: Запуск сервера Minecraft Java на Raspberry Pi
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Установите Java 21: sudo apt-get install -y openjdk-21-jre-headless; проверьте с помощью java -version.
2. Создайте папку (например, ~/mcserver) и скачайте jar-файл сервера с официальных загрузок Paper (или официальный vanilla jar-файл сервера). Проверьте файл командой file NAME; это должен быть Java-архив, а не HTML.
3. Первый запуск: java -Xms1G -Xmx2G -jar server.jar --nogui. Он остановится и создаст eula.txt. Пользователь должен принять EULA; установите eula=true только после согласия.
4. Настройки в server.properties: view-distance от 6 до 8 и simulation-distance от 4 до 6 на Pi; online-mode=true сохраняет проверку аккаунтов.
5. Запустите его как службу systemd с параметрами Restart=on-failure и установленным WorkingDirectory, чтобы он запускался после загрузки; читайте ошибки через journalctl -u NAME.
6. Плагины (Paper): поместите .jar файлы в папку plugins/ и перезапустите; проверьте лог на наличие ошибок.
7. Игроки в той же сети подключаются по локальному адресу Pi и порту 25565; для доступа из интернета требуется проброс портов или туннель.
Подводные камни: нехватка памяти (-Xmx слишком высокое для оперативной памяти Pi); повреждение мира при принудительном завершении сервера (используйте команду stop); слабый блок питания под нагрузкой.
