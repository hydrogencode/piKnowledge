title: Avoid mutating originals with the spread operator
keywords: spread operator kopyalama, orijinali degistirmeme, javascript immutability
1. Use the spread operator to copy an array or object's values into a new one.
2. Modify the new copy instead of the original, avoiding accidental shared mutation.
3. Remember that spread only performs a shallow copy, so nested objects are still shared.
4. Use a deeper cloning approach specifically when nested structures also need to be independent.
Pitfalls: spreading an object with nested objects inside only copies the top level; the nested objects remain shared references between the original and the copy.
