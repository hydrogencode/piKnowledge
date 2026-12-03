title: Track per-task state safely in async code with contextvars
keywords: contextvars kullanimi, async gorev bazli durum, global degisken sorunu asyncio
1. Create a ContextVar to hold state that should be specific to each running task.
2. Set and get its value within the relevant async code instead of using a plain global variable.
3. Confirm that concurrent tasks each see their own value rather than a shared one.
4. Use this pattern specifically when a plain global would get overwritten by concurrent tasks.
Pitfalls: using a regular global variable instead of contextvars in concurrent async code can let one task's state leak into or overwrite another's.
