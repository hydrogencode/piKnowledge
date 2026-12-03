title: Concurrent I/O with asyncio
keywords: asyncio, async await, eşzamanlı python
1. Use asyncio.run(main()); gather many tasks with asyncio.gather.
2. Use aiohttp or httpx for async HTTP; never call blocking functions inside async code.
Pitfalls: blocking calls freezing the loop.
