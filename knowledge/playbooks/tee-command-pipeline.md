title: Save and view output at once with tee
keywords: tee komutu kullanimi, ciktiyi hem dosyaya hem ekrana, pipeline log kaydi
1. Pipe a command's output into tee followed by a filename.
2. tee writes the output to the file while still passing it through to the next command or the terminal.
3. Use tee -a to append to an existing file instead of overwriting it.
4. Combine with sudo tee when writing to a file that needs elevated permissions from within a pipeline.
Pitfalls: redirecting with sudo alone doesn't elevate the redirection itself; sudo tee is the correct pattern for that case.
