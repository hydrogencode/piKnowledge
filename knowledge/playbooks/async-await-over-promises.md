title: Write cleaner async code with async/await
keywords: async await kullanimi, promise okunabilirlik, javascript asenkron yazim
1. Mark a function as async to allow using await inside it.
2. Use await in front of a promise-returning call to pause until it resolves.
3. Wrap awaited calls in try/catch to handle rejections, similar to synchronous error handling.
4. Remember that async/await is built on promises, so understanding promises still helps with deeper debugging.
Pitfalls: forgetting a try/catch around an awaited call that can reject leaves that specific error completely unhandled, unlike a promise chain with a trailing catch.
