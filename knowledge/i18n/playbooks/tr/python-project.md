source: 959e7bac4f9f
title: Bir Python programı yazın ve çalıştırın
keywords: python, script, program yaz, kod yaz, python script, otomasyon, automation, bot, scraper
1. Programı anlaşılır bir adla kendi klasörüne koyun; kodu bir dosyaya yazın, uzun bir python3 -c komutuna sıkıştırmayın.
2. Bağımlılıklar: apt paketlerini tercih edin (python3-NAME). Pip gerekirse bir venv oluşturun: python3 -m venv env, ardından env/bin/pip install komutunu kullanın.
3. Küçük bir girdiyse bir kez çalıştırın ve çıktının tamamını okuyun; izleme (traceback) çıktısındaki hataları düzeltin (önce son satırlar).
4. Tek bir hatanın her şeyi çökertmemesi için ağ çağrılarına zaman aşımı (timeout) ekleyin ve dosya ile ağ işlemlerinin etrafına try/except koyun.
5. Uzun süren işlemler: python3 -u ile çalıştırıp bir dosyaya loglayın veya bir systemd servisi oluşturun.
6. Özet kısmında kullanıcıya programı yeniden nasıl çalıştıracağını (tek komutla) gösterin.
Tuzağa düşmeyin: Bookworm üzerinde sistem Python'una pip install yapılması reddedilir; başka bir klasörden başlatıldığında bozulan göreceli yollar kullanmayın (script dosyasını baz alan yollar kullanın).
