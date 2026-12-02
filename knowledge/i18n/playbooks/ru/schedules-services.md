source: b4fb47fc0123
title: Запуск процессов автоматически (при загрузке, по расписанию)
keywords: every day, her gün, schedule, zamanla, otomatik çalıştır, açılışta, at boot, startup, service, servis, timer, reminder, hatırlat, background, her sabah, her akşam, her saat, every morning, every hour, daily, günlük, haftalık, weekly
1. Долго работающие программы: служба systemd в /etc/systemd/system/NAME.service с WorkingDirectory, ExecStart с полными путями, User, установленным на пользователя рабочего стола, если ему нужны его файлы, Restart=on-failure.
2. Повторяющиеся задачи: таймер systemd (NAME.timer с OnCalendar=daily или OnCalendar=*-*-* 8:00) плюс соответствующий NAME.service.
3. После создания юнитов: sudo systemctl daemon-reload, затем sudo systemctl enable --now NAME.service (или NAME.timer).
4. Проверка: systemctl status NAME, systemctl list-timers, journalctl -u NAME -n 50.
5. Программы с графическим интерфейсом при входе в систему требуют сеанса рабочего стола: файл автозапуска .desktop в каталоге пользователя ~/.config/autostart.
Подводные камни: относительные пути в ExecStart; служба, запущенная от имени root, записывает файлы, которые пользователь не может открыть; забыли выполнить daemon-reload.
