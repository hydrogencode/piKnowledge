title: Resolve a path's true location with realpath
keywords: realpath komutu kullanimi, symlink cozme, mutlak yol bulma
1. Run realpath followed by any file or directory path.
2. The command resolves any symlinks and relative components down to the final absolute path.
3. Use this when a script needs to know exactly where a file truly lives, not just a shortcut to it.
4. Compare realpath output for two paths to check whether they actually point to the same file.
Pitfalls: a path that doesn't exist yet causes realpath to behave differently across systems; check its specific flags for handling that case.
