source: 9791708ed224
title: Bir basmalı düğmeyi okuma
keywords: buton, button, düğme, basınca, push button, switch, anahtar, when_pressed, gpio input
1. gpiozero veya eşleşen Python kütüphanesini kullanın (önce apt python3-NAME); pinler BCM GPIO numaralarıdır.
2. Düğmeyi bir GPIO pini ile GND arasına bağlayın; gpiozero Button(PIN) dahili pull-up direncini açar.
3. button.when_pressed = fonksiyon ile basmalara tepki verin ve signal.pause() ile betiği canlı tutun.
4. Bir basma birkaç kez sayıldığında bounce_time=0.05 ekleyin.
5. Uzun basmalar için hold_time ve when_held kullanın.
Tuzaklar: düğmeyi 5 V'a bağlamak; signal.pause() komutunu unutmak, böylece betik hemen kapanır.
