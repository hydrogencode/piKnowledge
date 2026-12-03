title: Pass operations as arguments with the operator module
keywords: operator modulu kullanimi, fonksiyon olarak operator, functional python
1. Import functions like operator.add or operator.itemgetter from the operator module.
2. Pass these directly as arguments to functions like sorted or reduce instead of writing a small lambda.
3. Use operator.attrgetter similarly when sorting or extracting by an attribute name.
4. Prefer operator functions for simple cases, switching to a lambda only when logic gets more custom.
Pitfalls: operator.itemgetter and similar helpers expect consistent input shapes, so mixing item types in the same collection can raise errors partway through.
