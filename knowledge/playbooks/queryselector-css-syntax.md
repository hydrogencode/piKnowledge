title: Reuse CSS selector syntax with querySelector
keywords: queryselector kullanimi, css selector dom, javascript eleman secme
1. Call document.querySelector with a CSS selector string to find the first matching element.
2. Use querySelectorAll for every matching element, returned as a static NodeList.
3. Reuse familiar CSS selector patterns, like classes and attribute selectors, directly in the string.
4. Convert the NodeList to a real array with Array.from if you need full array methods on the result.
Pitfalls: forgetting that querySelectorAll returns a static snapshot means it won't automatically include elements added to the DOM afterward.
