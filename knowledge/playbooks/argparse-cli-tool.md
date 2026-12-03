title: Build a command-line tool with argparse
keywords: argparse kullanimi, komut satiri arac yapma, cli argumanlari, python terminal programi
1. Create an ArgumentParser and add each expected argument with add_argument.
2. Mark required positional arguments and optional ones with a leading dash separately.
3. Call parse_args to get a namespace object with all the parsed values.
4. Run the script with --help to see the automatically generated usage text.
Pitfalls: forgetting type=int on a numeric argument leaves it as a string and breaks later arithmetic.
