title: Convert a NodeList into a real array with Array.from
keywords: array from nodelist, dom listesi array donusumu, tam array metodu erisimi
1. Select multiple elements with querySelectorAll, which returns a NodeList.
2. Pass that NodeList into Array.from to get a genuine array.
3. Use full array methods like map and filter on the converted result.
4. Use the spread operator as an alternative shorthand for the same conversion.
Pitfalls: calling array-only methods like map directly on a raw NodeList without converting it first raises an error, since NodeList doesn't support every array method.
