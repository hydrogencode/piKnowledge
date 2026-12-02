source: 95333d3f3a83
タイトル: Wi-Fi、ネットワーク、およびインターネットの問題
keywords: wifi, wi-fi, internet yok, no internet, ağ, network, ip, bağlantı, connection, ethernet, dns, hotspot, router, modem, nmcli
1. 状態を確認する: nmcli device status、ip -br addr、および既知のパブリックアドレスへのping -c1を実行し、次に名前に対して実行して（DNSと接続性を切り分けるため）確認します。
2. Wi-Fiに接続する: nmcli device wifi listを実行し、次に nmcli device wifi connect "SSID" password "PASSWORD" を実行します（パスワードはユーザーが入力します）。
3. Wi-Fiがブロックされている場合はオンにする: rfkill unblock wifi を実行し、raspi-config nonint do_wifi_country TR で国を設定します。
4. DNSの問題: resolvectl status または cat /etc/resolv.conf を確認し、dig または nslookup でテストします。
5. エージェント自身が使用している接続は、フォールバックなしで変更しないでください。新しい接続プロファイルを追加することをお勧めします。
落とし穴: Wi-Fiの国設定が間違っていると一部のチャンネルが無効になります。古いアダプターでは5 GHzネットワークが表示されません。ホテルや学校などのキャプティブポータルでは、ユーザーによるブラウザでのログインが必要です。
