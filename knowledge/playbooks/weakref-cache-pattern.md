title: Build caches that don't block garbage collection with weakref
keywords: weakref modulu kullanimi, cache bellek yonetimi, zayif referans python
1. Import weakref and create a WeakValueDictionary instead of a regular dictionary for the cache.
2. Objects stored this way can still be garbage collected once nothing else references them.
3. Use this pattern when a cache shouldn't be the reason an object stays alive indefinitely.
4. Check that cached objects actually support weak references, since not every type does.
Pitfalls: some built-in types don't support weak references at all, so trying to store them raises an error at cache insertion time.
