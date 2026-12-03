title: Choose map or forEach based on whether you need a new array
keywords: javascript map foreach farki, yeni array dondurme, side effect kullanimi
1. Use map when you need to transform each item and collect the results into a new array.
2. Use forEach when you're just performing a side effect for each item, with no array needed back.
3. Avoid using map's return value for side effects alone, since that discards the created array wastefully.
4. Chain map with other array methods like filter when building a transformation pipeline.
Pitfalls: using map purely for side effects and ignoring its returned array wastes memory building an array that's never actually used.
