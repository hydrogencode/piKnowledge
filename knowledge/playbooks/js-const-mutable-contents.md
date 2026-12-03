title: Understand why const doesn't make objects immutable
keywords: javascript const nesne degisimi, const ama mutable, array icerik degistirme
1. Declare an array or object with const as usual.
2. Try reassigning the variable itself, which correctly raises an error.
3. Try changing a property or pushing an item into the existing object or array, which works fine.
4. Use a freezing method if you need the contents to be truly unchangeable.
Pitfalls: assuming const alone protects an object's contents from being modified is a common misunderstanding that leads to unexpected mutation bugs.
