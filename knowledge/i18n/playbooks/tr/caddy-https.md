source: 59c80d4d7e31
title: Caddy ile Otomatik HTTPS
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. Caddy'yi Debian paketlerinden kurun; yapılandırma dosyası Caddyfile'dır.
2. Site alan adını ve yerel porta reverse_proxy içeren bir blok otomatik olarak sertifika alır.
3. Alan adı yönlendiricinin genel adresine işaret etmeli ve 80 ile 443 numaralı portlar Pi'ye yönlendirilmelidir.
4. Sertifika başarısız olursa journalctl -u caddy ile günlükleri kontrol edin.
Pitfalls: CGNAT internet bağlantıları gelen bağlantıları alamaz; DNS henüz güncellenmemiş olabilir.
