title: Count items quickly with collections.Counter
keywords: collections counter kullanimi, eleman sayma python, sik gecen eleman bulma
1. Import Counter from collections and pass it any iterable to get counts per item.
2. Use most_common to get the top items ranked by frequency.
3. Combine two Counters with addition to merge their tallies together.
4. Use Counter instead of manually building and updating a dictionary of counts.
Pitfalls: Counter treats items as dictionary keys, so unhashable items like lists will raise an error if passed directly.
