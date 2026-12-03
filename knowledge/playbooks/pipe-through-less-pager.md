title: Scroll through long output by piping into less
keywords: less pager kullanimi, uzun cikti kaydirma, terminal sonucu inceleme
1. Pipe any command's output into less instead of letting it scroll past in the terminal.
2. Use the arrow keys or page up and down to navigate through the paged output.
3. Search within the output by pressing / followed by a search term.
4. Press q to quit the pager and return to the normal prompt.
Pitfalls: piping color-coded output into less without the right flag can show raw escape codes instead of the intended colors.
