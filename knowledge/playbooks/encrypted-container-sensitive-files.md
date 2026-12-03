title: Protect sensitive files with an encrypted container
keywords: encrypted container kullanimi, sifreli dosya kutusu, tasinabilir surucu guvenligi
1. Create an encrypted container file or volume using a trusted encryption tool.
2. Mount it with the correct passphrase whenever you need to access its contents.
3. Unmount it when finished, returning the contents to an unreadable state.
4. Use this especially for sensitive files stored on a portable or shared drive.
Pitfalls: forgetting the passphrase for an encrypted container generally means the contents are permanently unrecoverable, with no simple reset option.
