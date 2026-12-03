title: Clean up indented triple-quoted strings with textwrap.dedent
keywords: textwrap dedent kullanimi, girintili string temizleme, python coklu satir metin
1. Write a triple-quoted string indented to match the surrounding code for readability.
2. Pass the string through textwrap.dedent to remove the common leading whitespace.
3. Combine with strip if there's also unwanted leading or trailing blank lines.
4. Use this pattern for embedded multi-line text like help messages or templates.
Pitfalls: dedent only removes whitespace common to every line, so one inconsistently indented line prevents it from cleaning up as expected.
