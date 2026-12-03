title: Use asyncio.sleep instead of time.sleep in async code
keywords: time sleep asyncio sleep farki, event loop engelleme, async kod bekleme
1. Use asyncio.sleep within an async function whenever a delay is needed.
2. Avoid time.sleep in async code, since it blocks the entire event loop rather than just the current task.
3. Await the asyncio.sleep call so control properly returns to the event loop during the wait.
4. Test with multiple concurrent tasks to confirm the delay doesn't stall the others.
Pitfalls: a single time.sleep call buried in otherwise async code freezes every other concurrent task for the full duration of the sleep.
