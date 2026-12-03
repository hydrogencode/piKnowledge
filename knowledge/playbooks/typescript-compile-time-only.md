title: Remember TypeScript's type checks don't exist at runtime
keywords: typescript compile time check, runtime tip kontrolu yok, derlenmis javascript
1. Write TypeScript code with type annotations as usual during development.
2. Compile it to plain JavaScript, which strips out all the type information.
3. Understand that the resulting JavaScript enforces no types at runtime.
4. Add explicit runtime validation separately for data coming from outside the type-checked codebase, like an API response.
Pitfalls: trusting that a value matches its TypeScript type just because it compiled can fail badly for data coming from an external source that wasn't actually type-checked.
