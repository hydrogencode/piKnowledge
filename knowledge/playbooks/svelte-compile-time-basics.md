title: Understand Svelte's compile-time approach
keywords: svelte compile time, runtime overhead azaltma, derleme zamaninda framework
1. Write a Svelte component using its template syntax as usual.
2. Run the build step, which compiles the component into plain JavaScript ahead of time.
3. Ship the compiled output, which has less runtime framework code than some alternatives.
4. Compare bundle size and runtime performance against a framework that ships a larger runtime library.
Pitfalls: relying on a plugin or pattern that assumes a traditional virtual DOM runtime can behave unexpectedly in Svelte's compile-time model.
