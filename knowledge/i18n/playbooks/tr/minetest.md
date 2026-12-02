source: 2174d1798241
title: Raspberry Pi üzerinde Minetest (Luanti)
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. Kurulum: sudo apt-get install -y minetest (ikili dosya /usr/games/minetest konumundadır; root'un PATH değişkeni /usr/games dizinini içermeyebilir).
2. Pencerenin görünmesi için masaüstü kullanıcısı olarak başlatın: minetest &, veya doğrudan bir dünyaya girmek için: minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game.
3. debug.txt dosyasına yazılamadığı (Permission denied) söylenirse, ~/.minetest daha önceki bir root çalışmasından dolayı root'a aittir: chown komutu ile sahipliği kullanıcıya geri verin.
4. Başlangıçta alınan bir segmentation fault hatası genellikle ekran olmadan root olarak başlatıldığını veya GPU sürücüsünün başarısız olduğunu gösterir; DISPLAY=:0 ile kullanıcı olarak başlatın.
5. Kontroller: w a s d hareket (tuşu basılı tutun), space zıplama, fare bakış, sol tık kazma, sağ tık yerleştirme, i envanter, Escape menü ve fareyi serbest bırakma, F5 kamera açısı.
6. Pi üzerinde hız ayarları: menüden görüş mesafesini düşürün, yumuşak aydınlatmayı ve gölgelendiricileri kapatın.
7. Çıkmak için Escape tuşunu kullanın ve dünyanın kaydedilmesi için Exit to OS seçeneğine tıklayın.
