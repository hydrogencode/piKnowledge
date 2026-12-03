title: Understand how exceptions propagate from a coroutine
keywords: coroutine exception propagation, async hata yayilimi, await ile hata yakalama
1. Raise an exception inside an async function just as you would in a regular one.
2. Catch it with a normal try/except around the await call in the calling code.
3. Remember that an unawaited coroutine's exception won't surface until it's actually awaited.
4. Handle exceptions individually when awaiting several coroutines, especially within gather.
Pitfalls: an exception inside a coroutine that's created but never awaited can go completely unnoticed instead of surfacing as a visible error.
