title: Group consecutive items with itertools.groupby
keywords: itertools groupby, python gruplama, ardisik eleman gruplama, veri gruplama
1. Sort the input list by the key you want to group on, since groupby only groups consecutive matches.
2. Call groupby with the sorted data and a key function.
3. Iterate the result, converting each group's iterator to a list before reusing it.
4. Use this pattern for quick aggregation without a full dataframe library.
Pitfalls: skipping the sort step silently produces many small single-item groups instead of the expected grouping.
