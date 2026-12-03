title: Reduce memory use with __slots__
keywords: python slots kullanimi, bellek optimizasyonu sinif, instance dictionary azaltma
1. Add a __slots__ tuple listing the attribute names a class is allowed to have.
2. Instances of the class then skip the usual per-instance dictionary, saving memory.
3. Use this specifically when creating a very large number of instances of a simple class.
4. Avoid __slots__ on classes that need dynamic attributes added after creation.
Pitfalls: a class using __slots__ can't have arbitrary new attributes added later, which breaks code that relied on that flexibility.
