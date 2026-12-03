title: Remember that calling an async function alone doesn't run it
keywords: async function await gerekliligi, coroutine calistirilmadi, python asyncio hata
1. Call an async function and notice it returns a coroutine object, not the actual result.
2. Use await in front of the call within another async function to actually run it.
3. Use asyncio.run or asyncio.create_task if you need to start it from synchronous code or run it concurrently.
4. Check for an "unawaited coroutine" warning, which signals this exact mistake.
Pitfalls: forgetting await silently creates a coroutine object that never actually executes, often producing no error beyond an easily missed warning.
