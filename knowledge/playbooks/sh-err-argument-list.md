title: Fix 'Argument list too long'
keywords: argument list too long, çok fazla dosya
1. Use find -exec ... + or xargs instead of a huge glob.
Pitfalls: loops over unquoted globs.
