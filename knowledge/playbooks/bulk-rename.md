title: Rename many files
keywords: toplu yeniden adlandır, bulk rename, dosya isimleri değiştir
1. Plan names with a dry run that prints old and new names.
2. Use mv -n to avoid overwriting; keep extensions.
3. perl rename or a Python script for patterns.
Pitfalls: collisions.
