source: 841eba0aaa27
title: Güvenilir bash betikleri yazın
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. Bir bash shebang ile başlayın ve set -euo pipefail komutunu ayarlayın.
2. Değişkenleri tırnak içine alın, fonksiyonlar kullanın ve gerekli komutları command -v ile kontrol edin.
3. Geçici dosyalar için mktemp kullanın ve bunları temizlemek için trap komutundan yararlanın.
4. Betik üzerinde shellcheck çalıştırın (apt shellcheck).
5. Sorunların bulunabilmesi için betiğin yaptıklarını günlüğe kaydedin.
Pitfalls: tırnak içine alınmamış değişkenler; ls çıktısını ayrıştırmak.
