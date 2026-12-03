title: Prompt for input on one line with read -p
keywords: read -p kullanimi, bash kullanici girdisi, tek satirda prompt
1. Use read -p followed by a prompt string and a variable name in a bash script.
2. The prompt displays, then the script waits for the user to type a response.
3. Use -s alongside -p for input that shouldn't be echoed to the screen, like a password.
4. Validate the entered value before using it further in the script.
Pitfalls: forgetting -s when prompting for sensitive input leaves it visible in the terminal as it's typed.
