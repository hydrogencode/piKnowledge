title: Keep a list sorted efficiently with the bisect module
keywords: bisect modulu kullanimi, sirali liste ekleme, hizli insert konumu
1. Import bisect and use bisect.insort to insert a value while keeping the list sorted.
2. Use bisect.bisect_left or bisect_right to find where a value would go without actually inserting it.
3. Prefer this over re-sorting the whole list after every insertion for better performance on large lists.
4. Keep in mind the list must already be sorted for bisect's logic to work correctly.
Pitfalls: using bisect functions on a list that isn't already sorted produces results that look plausible but are actually wrong.
