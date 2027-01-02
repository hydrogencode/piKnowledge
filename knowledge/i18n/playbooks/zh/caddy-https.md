source: 59c80d4d7e31
title: 使用 Caddy 实现自动 HTTPS
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. 从 Debian 软件包安装 Caddy；其配置文件为 Caddyfile。
2. 包含站点域名并反向代理到本地端口的代码块会自动获取证书。
3. 域名必须指向路由器的公网地址，且 80 和 443 端口必须转发到 Pi。
4. 如果证书获取失败，请使用 journalctl -u caddy 查看日志。
陷阱：CGNAT 网络连接无法接收传入连接；DNS 尚未更新。
