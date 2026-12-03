title: Speed up repeated function calls with lru_cache
keywords: python lru_cache, fonksiyon hizlandirma, memoization, tekrar hesaplama onleme
1. Import lru_cache from functools and decorate the function whose results should be cached.
2. Set maxsize to bound memory use, or None for an unbounded cache.
3. Call cache_clear on the function if inputs change in a way the cache can't detect.
4. Only cache pure functions, since cached results ignore any side effects or external state changes.
Pitfalls: caching a function with mutable arguments can raise an error, since dicts and lists aren't hashable.
