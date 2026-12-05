source: a3c6d8280fbd
title: PiとArduino間の通信
keywords: arduino pi haberleşme, seri protokol
1. 末尾に改行コードを付けて短いテキスト行を送信し、両側で解析します。
2. Arduinoがリセットされるため、ポートを開いた後約2秒間待機します。
Pitfalls: リセットが完了する前に送信してしまうこと。
