title: Capture command output with $(...) in bash
keywords: command substitution bash, komut ciktisini degiskene atama, bash dollar parantez
1. Wrap a command in $(...) to capture its standard output as a string.
2. Assign the result to a variable or use it directly as an argument to another command.
3. Prefer $(...) over the older backtick syntax, since it nests more cleanly.
4. Quote the substitution when the output might contain spaces, to avoid word splitting.
Pitfalls: leaving a command substitution unquoted can split its output into multiple arguments unexpectedly.
