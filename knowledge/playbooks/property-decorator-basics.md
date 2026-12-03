title: Compute attribute-like values with property
keywords: python property decorator, hesaplanan alan, method gibi attribute
1. Decorate a method with @property to let it be accessed without parentheses, like a plain attribute.
2. Add a matching setter method decorated with @name.setter if the value should be assignable too.
3. Use properties to validate or compute a value on access, while keeping the calling code simple.
4. Avoid putting expensive or slow logic behind a property, since callers won't expect a method call's cost.
Pitfalls: a property with an expensive computation hidden behind simple attribute syntax can silently cause performance problems.
