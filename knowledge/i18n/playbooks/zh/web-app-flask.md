source: aac3b8324a6c
title: 构建并运行一个小型 Web 应用 (Flask)
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. 安装: sudo apt-get install -y python3-flask (或使用带有 pip install flask 的 venv)。
2. 将应用放入其自己的文件夹中: app.py, 用于 HTML 的 templates/ 文件夹, 以及用于 CSS 和 JS 的 static/ 文件夹。
3. 当其他设备必须访问时，在所有接口上运行: app.run(host 设置为所有接口, port 5000)。对于任何长期运行的程序，请保持 debug 关闭。
4. 在没有浏览器的情况下测试: 使用带有 app.test_client().get('/') 的 python3 -c，并检查 status_code 200 和文本。
5. 然后以桌面用户身份在 Chromium 中打开它，并截图以检查页面显示是否正确。
6. 在任务完成后保持其运行: 配置一个带有 WorkingDirectory 和 Restart=on-failure 的 systemd 服务。
7. 当有大量记录时，将数据存储在 SQLite (sqlite3 模块) 中，而不是文本文件。
Pitfalls: 端口已被占用 (通过 ss -ltnp 查找); 未找到模板 (文件夹名称错误); 代码更改后忘记重启。
