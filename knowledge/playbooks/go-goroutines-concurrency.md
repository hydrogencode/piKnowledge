title: Run lightweight concurrent tasks with Go's goroutines
keywords: go goroutine kullanimi, hafif concurrency, go dilinde paralel gorev
1. Start a goroutine by adding the go keyword before a function call.
2. Use channels to safely pass data between goroutines instead of sharing variables directly.
3. Run many goroutines at once, since they're much lighter weight than full operating system threads.
4. Use sync.WaitGroup to wait for a group of goroutines to finish before continuing.
Pitfalls: forgetting to synchronize access to shared data between goroutines can cause subtle race conditions that don't show up every run.
