title: Iterate asynchronously with async generators
keywords: async generator kullanimi, async for python, asenkron veri uretimi
1. Define a function with async def that uses yield instead of return.
2. Iterate over it elsewhere using async for instead of a regular for loop.
3. Use this pattern when each item requires an async operation, like a network fetch, to produce.
4. Combine with asyncio.gather only when you specifically need concurrent, not sequential, iteration.
Pitfalls: trying to iterate an async generator with a regular for loop instead of async for raises an error, since the two protocols aren't interchangeable.
