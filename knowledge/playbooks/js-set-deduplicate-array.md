title: Deduplicate an array in one line with Set
keywords: javascript set deduplicate, tekil deger array, tekrar eleman temizleme
1. Pass the array into the Set constructor to get a collection of only unique values.
2. Spread the Set back into a new array if you need an array rather than a Set object.
3. Use this for primitive values like numbers or strings, which compare directly by value.
4. Write a different deduplication approach for arrays of objects, since Set compares object references, not contents.
Pitfalls: using Set to deduplicate an array of objects won't remove items that look identical but are actually separate object references.
