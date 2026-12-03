title: Produce values lazily with generator functions
keywords: python generator yield, lazy deger uretimi, bellek verimli dongu, generator fonksiyon
1. Write a function that uses yield instead of return to produce one value at a time.
2. Call the function to get a generator object, then iterate it with a for loop or next().
3. Use generators for large or infinite sequences where building a full list would waste memory.
4. Combine generators in a pipeline, passing one generator's output into another.
Pitfalls: a generator can only be iterated once; trying to loop over it again after exhaustion yields nothing.
