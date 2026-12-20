source: 64a3a1a4b44b
title: Bluetoothデバイスがペアリングまたは接続できない
keywords: bluetooth bağlanmıyor, pairing failed, eşleşmiyor, bluetooth sorunu
1. サービスを再起動します: sudo systemctl restart bluetooth; rfkill listを確認します。
2. bluetoothctl内で: ADDRESSを削除し、scan on、pair、trust、connectを実行してデバイスをペアリングモードにします。
3. オーディオデバイスにはユーザーセッションでPipeWireが実行されている必要があります。
4. Wi-FiとBluetoothはアンテナを共有しているため、Wi-Fiの負荷が高いとオーディオが乱れることがあります。
Pitfalls: デバイスが別のスマートフォンにペアリングされている。
