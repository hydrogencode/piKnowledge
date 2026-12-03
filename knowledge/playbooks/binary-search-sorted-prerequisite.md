title: Confirm data is sorted before using binary search
keywords: binary search sorted prerequisite, siralanmamis veri hatasi, on kosul kontrolu
1. Check that your dataset is actually sorted before applying a binary search.
2. Sort the data first if it isn't already, accounting for that extra cost.
3. Use a linear search instead if sorting isn't worth the overhead for a one-off search.
4. Test the binary search against a known sorted dataset to confirm correct behavior.
Pitfalls: running a binary search on unsorted data produces results that can look plausible but are actually unreliable and incorrect.
