title: Use a try block's else clause instead of a flag variable
keywords: try else clause python, flag degiskeni yerine, hata yoksa calisan kod
1. Write a try block containing the code that might raise an exception.
2. Add an else clause after the except blocks, which runs only if no exception occurred.
3. Use this instead of setting and checking a separate boolean flag variable.
4. Keep the else block focused on code that should run specifically on the success path.
Pitfalls: placing code in the try block itself that doesn't actually need to be protected can accidentally suppress exceptions that code would otherwise raise.
