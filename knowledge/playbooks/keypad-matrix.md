title: Matrix keypad (4x4)
keywords: keypad, tuş takımı, 4x4, matrix keypad, şifre paneli
1. Connect rows as outputs and columns as inputs with pull-ups (or use a keypad library).
2. Scan by setting one row low at a time and reading the columns.
3. Debounce and wait for key release.
Pitfalls: two keys pressed at once confusing a simple scan.
