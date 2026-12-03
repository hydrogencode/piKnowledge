title: Coordinate producers and consumers with asyncio.Queue
keywords: asyncio queue kullanimi, producer consumer coordinasyonu, kuyruk tabanli is dagitimi
1. Create an asyncio.Queue shared between producer and consumer coroutines.
2. Have producers put items onto the queue as they become available.
3. Have consumers await getting items from the queue and process them as they arrive.
4. Use queue.join and task_done to know when all queued work has been processed.
Pitfalls: forgetting to call task_done after processing an item can make queue.join wait forever, since it never sees the work as complete.
