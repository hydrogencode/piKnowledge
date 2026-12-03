title: Read the full file, not just the diff, when reviewing a pull request
keywords: pull request inceleme, diff disinda dosya okuma, kod inceleme eksik baglam
1. Review the highlighted diff first to see exactly what changed.
2. Open the full file afterward when the change touches logic that depends on surrounding context.
3. Check how the changed function is called elsewhere in the codebase, not just how it's defined.
4. Leave review comments referencing specific lines so the author can find them quickly.
Pitfalls: a diff alone can hide the fact that a changed function's new behavior breaks an assumption made somewhere else in the file.
