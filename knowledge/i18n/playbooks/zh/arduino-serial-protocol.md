source: a3c6d8280fbd
标题：树莓派与 Arduino 之间的通信
keywords: arduino pi haberleşme, seri protokol
1. 发送末尾带有换行符的短文本行；在双方进行解析。
2. 打开端口后等待约 2 秒，因为 Arduino 会进行重置。
陷阱：在重置完成之前发送数据。
