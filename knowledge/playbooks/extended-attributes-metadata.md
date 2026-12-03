title: Store extra metadata with a file's extended attributes
keywords: extended attributes dosya, xattr kullanimi, standart izin disinda metadata
1. Check whether the filesystem in use supports extended attributes before relying on them.
2. Use a tool like getfattr and setfattr to read and write extended attributes on a file.
3. Store small pieces of extra metadata this way instead of inventing a separate sidecar file.
4. Remember that copying a file with some tools can silently drop its extended attributes.
Pitfalls: moving a file to a filesystem that doesn't support extended attributes silently loses that metadata with no warning.
