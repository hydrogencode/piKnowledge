source: 95333d3f3a83
title: Wi-Fi、网络和互联网问题
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. 检查状态：运行 nmcli device status, ip -br addr, 并 ping -c1 到一个已知的公共地址，然后再 ping 一个域名（以区分 DNS 问题和连接问题）。
2. 加入 Wi-Fi：运行 nmcli device wifi list，然后运行 nmcli device wifi connect "SSID" password "PASSWORD"（由用户提供密码）。
3. 如果 Wi-Fi 被禁用则开启：运行 rfkill unblock wifi；使用 raspi-config nonint do_wifi_country TR 设置国家/地区。
4. DNS 问题：运行 resolvectl status 或 cat /etc/resolv.conf；使用 dig 或 nslookup 进行测试。
5. 除非有备用方案，否则切勿更改代理本身使用的连接；建议优先添加新的连接配置文件。
陷阱：错误的 Wi-Fi 国家/地区设置会导致某些信道不可用；旧适配器无法识别 5 GHz 网络；需要用户通过浏览器登录的强制门户（如酒店、学校网络）。
