title: Write a class-based context manager
keywords: python context manager sinif, enter exit metodu, with ifadesi sinifla
1. Define a class with __enter__ and __exit__ methods instead of using the contextmanager decorator.
2. Return the resource to manage from __enter__, often self or a related object.
3. Handle cleanup in __exit__, which also receives exception details if one occurred inside the with block.
4. Choose a class-based approach over a decorator when the context manager needs more internal state.
Pitfalls: forgetting to return True from __exit__ when you want to suppress an exception means it propagates even though you handled it.
