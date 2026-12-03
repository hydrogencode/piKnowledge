title: Feed multiline input to a command with a here-document
keywords: here document bash, coklu satir girdi, temp dosya olmadan input
1. Use << followed by a delimiter word to start a here-document in a shell script.
2. Write the multiline content directly in the script, ending with the same delimiter on its own line.
3. The command receiving the here-document treats it as if it were piped input.
4. Use this instead of creating and cleaning up a separate temporary file for simple cases.
Pitfalls: forgetting to quote the delimiter when variable expansion inside the here-document isn't wanted can cause unexpected substitutions.
