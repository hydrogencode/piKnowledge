title: Help React track list items correctly with the key prop
keywords: react key prop kullanimi, liste render optimizasyonu, ogeleri takip etme
1. Assign a unique, stable key to each item when rendering a list in React.
2. Avoid using the array index as the key if items can be reordered, added or removed.
3. Use a genuinely unique identifier from the data itself whenever one is available.
4. Watch for console warnings about missing keys, which point to a list rendered without this prop.
Pitfalls: using array index as a key for a reorderable list can cause React to mix up which component instance corresponds to which actual data item.
