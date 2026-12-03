title: Locate files with combined find filters
keywords: find komutu filtre, dosya arama kosullari, name mtime size birlikte kullanma
1. Use -name to match files by filename pattern.
2. Add -mtime to filter by how recently a file was modified.
3. Add -size to filter by file size, using suffixes like +100M for larger than a value.
4. Combine filters together, since find treats multiple conditions as a logical AND by default.
Pitfalls: forgetting to quote a wildcard pattern lets the shell expand it before find ever sees it, producing unexpected matches.
