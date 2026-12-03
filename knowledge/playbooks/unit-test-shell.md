title: Quickly check a result from the shell
keywords: sonucu kontrol et, verify, test et, doğrula, check output
1. Check files exist and are not empty with test -s.
2. Check content with grep -q and command exit codes.
3. Compare against expected output with diff.
4. Report what was checked.
Pitfalls: trusting exit code 0 from background starts.
