title: Write a decorator that accepts its own arguments
keywords: python decorator argumanli, parametreli decorator yazma, cok katmanli fonksiyon
1. Write an outer function that accepts the decorator's own arguments.
2. Have that outer function return the actual decorator function.
3. The actual decorator then wraps the target function as usual, with access to the outer arguments.
4. Apply the decorator using call syntax, passing arguments just like calling a regular function.
Pitfalls: forgetting one of the three nested layers of functions is a common source of confusing errors when building an argument-accepting decorator for the first time.
