source: b2dfdb024db4
title: 在代码中处理 API 密钥和密码
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. 将密钥保存在环境变量或代码文件夹外权限为 600 的文件中。
2. 在启动时加载它们，切勿打印；在日志中对它们进行脱敏处理。
3. 将密钥文件添加到 .gitignore 中。
4. 如果密钥泄露，用户应撤销该密钥并创建一个新的。
Pitfalls: 截图、日志或 git 历史记录中的密钥。
