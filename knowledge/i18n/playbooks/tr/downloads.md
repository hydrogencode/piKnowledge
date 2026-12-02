source: 9471aa698403
title: Yazılım ve dosyaları doğru şekilde edinme
keywords: download, indir, install, kur, yükle, installer, deb, appimage, release, github, launcher, jar, zip, captcha
1. Önce paket yöneticisini deneyin: apt-cache search NAME, ardından sudo apt-get install -y PACKAGE. En güvenli yoldur ve Pi'nin CPU'suna uygundur.
2. Sırada projenin GitHub sürümleri var: releases API varlıkları listeler; CPU'nuz için olanı seçin (64-bit Pi OS üzerinde arm64 veya aarch64, 32-bit üzerinde armhf). x86_64 veya amd64 sürümlerinden kaçının.
3. curl -fL -o FILE URL ile indirin, ardından file FILE ile kontrol edin: bir HTML dosyası hata veya giriş sayfası anlamına gelir. Proje yayınlıyorsa sha256sum değerini karşılaştırın.
4. Bir CAPTCHA veya "insan olduğunuzu doğrulayın" sayfası: çözmeyin veya atlamayın. Kullanıcıdan yardım isteyin ve aynı zamanda dosyayı başka bir resmi kaynaktan arayın.
5. AppImage: chmod +x, ardından masaüstü kullanıcısı olarak çalıştırın. Java .jar: java -jar ile çalıştırın. Arşivler: türünü kontrol edin, ardından kendi klasörüne açın.
6. Bir kabuğa yönlendirilen (piped) bilinmeyen kurulum betiklerini çalıştırmayın; önce indirin, okuyun, sonra çalıştırın.
Pitfalls: yanlış CPU mimarisi (ikili dosya çalıştırılamaz); beklenen isimle kaydedilmiş bir hata sayfası; kullanıcının göremediği root dizinine indirme.
