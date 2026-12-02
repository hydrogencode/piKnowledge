source: 37dfdb458d3f
title: Pi'ye uzaktan erişim (SSH, VNC, dosya paylaşımı)
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH: sudo systemctl enable --now ssh; aynı ağdan ssh USER@PI-ADDRESS ile bağlanın. Adresi hostname -I ile kontrol edin.
2. Uzak masaüstü: Raspberry Pi OS bir VNC sunucusu içerir (raspi-config nonint do_vnc 0 veya Wayland üzerinde wayvnc); telefonda veya PC'de bir VNC görüntüleyici uygulaması kullanın.
3. Dosyaları kopyala: scp FILE USER@PI-ADDRESS:~/ veya bir SFTP uygulaması; Windows paylaşımı için samba kurun ve tüm ev dizinini değil, tek bir klasörü paylaşın.
4. Parolaları güçlü tutun ve bu bağlantı noktalarını yönlendiricide açmayın; ev dışından erişim için bunun yerine bir VPN veya tünel kullanın.
5. Ağ ayarlarını, geri dönüş yolu olmadan mevcut bağlantıyı koparabilecek şekilde asla değiştirmeyin.
Pitfalls: Yeni imajlarda SSH'ın kapalı olması; Pi'nin adresinin değişmesi (yönlendiricide rezerve edin); güvenlik duvarı kurallarının portu engellemesi.
