source: 959e7bac4f9f
title: 编写并运行 Python 程序
keywords: python, script, program yaz, kod yaz, python script, otomasyon, automation, bot, scraper
1. 将程序放在带有清晰名称的独立文件夹中；将代码写入文件，不要将其塞入很长的 python3 -c 中。
2. 依赖项：首选 apt 软件包 (python3-NAME)。如果需要 pip，请创建一个 venv：python3 -m venv env，然后使用 env/bin/pip install。
3. 使用少量输入运行一次并读取完整输出；从 traceback 修复错误（先看最后几行）。
4. 为网络调用添加超时，并在文件和网络操作周围加上 try/except，以便单次失败不会导致整体崩溃。
5. 长时间运行：使用 python3 -u 运行并记录到文件，或者制作一个 systemd 服务。
6. 在总结中向用户展示如何再次运行它（一条命令）。
Pitfalls: Bookworm 系统会拒绝向系统 Python 中 pip install；从其他文件夹启动时会失效的相对路径（使用基于脚本文件的路径）。
