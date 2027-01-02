source: 59c80d4d7e31
title: Caddyを使用した自動HTTPS
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. DebianパッケージからCaddyをインストールします。設定ファイルはCaddyfileです。
2. サイトのドメイン名とローカルポートへのreverse_proxyを指定したブロックにより、証明書が自動的に取得されます。
3. ドメインはルーターのグローバルIPアドレスを指している必要があり、ポート80および443がPiに転送されている必要があります。
4. 証明書の取得に失敗した場合は、journalctl -u caddyでログを確認してください。
Pitfalls: CGNAT環境のインターネット接続では外部からの接続を受信できません。また、DNSがまだ更新されていない可能性があります。
