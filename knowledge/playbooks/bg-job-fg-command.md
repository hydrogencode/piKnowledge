title: Bring a background job back to the foreground
keywords: bash fg komutu, arka plan isi one getirme, job control bash
1. Start a long-running command with & at the end to send it to the background.
2. Use jobs to list currently running background jobs in the shell.
3. Run fg followed by a job number to bring a specific job back to the foreground.
4. Use ctrl-z to pause a foreground job and bg to resume it in the background instead.
Pitfalls: closing the terminal without properly detaching a background job can terminate it along with the shell session.
