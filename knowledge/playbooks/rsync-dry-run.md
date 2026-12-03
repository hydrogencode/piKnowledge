title: Preview an rsync operation safely with --dry-run
keywords: rsync dry run, kopyalama onizleme, silme onizleme, guvenli rsync kullanimi
1. Add --dry-run to an rsync command to see exactly what it would do without changing anything.
2. Review the listed files, especially any marked for deletion when using --delete.
3. Remove --dry-run once the preview looks correct to actually run the operation.
4. Combine with -v for verbose output that makes the preview easier to read.
Pitfalls: skipping the dry run before a command that includes --delete can permanently remove files you meant to keep.
