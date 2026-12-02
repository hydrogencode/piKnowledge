source: 5e72a2719414
title: 制作一个小型的可玩游戏
keywords: oyun yap, make a game, yılan, snake, tetris, pong, flappy, platform oyunu, pygame, oyun yaz, game, mini oyun
1. 制作桌面游戏请使用 pygame (python3-pygame)；制作浏览器游戏则使用包含 canvas 和 JavaScript 的单个 HTML 文件。
2. 保持循环简单：处理事件、更新、绘制、clock.tick(60)。显示得分以及带有重新开始功能的清晰游戏结束画面。
3. 屏幕上必须列出控制方式（方向键、空格键）。从一个小窗口 (800x600) 开始。
4. 以桌面用户身份运行它以便窗口能够显示；截取屏幕截图以检查它是否真的在运行。
5. 在宣布游戏可玩之前，通过屏幕控制（按住按键）玩几秒钟来测试它。
6. 将其保存在用户可以找到的地方，并告诉他们如何启动它。
Pitfalls: 游戏正在运行但窗口作为 root 用户在无屏幕环境下打开；没有 clock.tick 导致速度太快；在第一次碰撞时崩溃。
