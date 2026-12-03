title: Write a command-line tool in Python
keywords: komut satırı aracı, cli tool, argparse, python script yaz, terminal programı, command line
1. Use argparse for options and help text; keep the main logic in functions.
2. Read paths relative to the script with pathlib (Path(__file__).parent).
3. Print errors to stderr and exit with a nonzero code on failure.
4. Test with --help and a small real input.
5. Make it runnable: a shebang line and chmod +x, or tell the user the python3 command.
Pitfalls: hard-coded paths; swallowing exceptions silently.
