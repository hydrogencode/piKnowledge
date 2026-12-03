title: Write context managers quickly with contextmanager
keywords: contextlib contextmanager, with ifadesi yazma, kaynak yonetimi python, generator context
1. Import contextmanager from contextlib and decorate a generator function.
2. Put setup code before yield and cleanup code after it.
3. Use try/finally around the yield so cleanup runs even if the with block raises an error.
4. Use the function with a normal with statement just like a class-based context manager.
Pitfalls: forgetting the finally block means cleanup is skipped whenever the wrapped code raises an exception.
