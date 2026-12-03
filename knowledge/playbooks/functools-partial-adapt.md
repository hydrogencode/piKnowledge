title: Adapt a function's signature with functools.partial
keywords: functools partial kullanimi, fonksiyon imzasi uyarlama, sabit argumanli fonksiyon
1. Import partial from functools and call it with a function and some fixed arguments.
2. Use the returned partial function as if it were the original with those arguments pre-filled.
3. Pass the partial function to code that expects a specific simpler signature, like a callback.
4. Use this instead of writing a small throwaway wrapper function for the same purpose.
Pitfalls: a partial function with a fixed keyword argument can still be called with a conflicting positional argument, raising an error if the call doesn't account for it.
