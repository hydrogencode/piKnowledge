title: Check multiple prefixes at once with startswith and endswith
keywords: startswith endswith tuple, coklu onek kontrolu, python string metodu
1. Pass a tuple of possible prefixes to startswith instead of checking each one separately.
2. Use the same tuple approach with endswith for checking multiple possible suffixes.
3. Combine this with a loop over filenames to filter by several extensions at once.
4. Use this instead of chaining several or conditions together for the same check.
Pitfalls: passing a plain string instead of a tuple to these methods only checks for that single exact value, not each individual character as separate options.
