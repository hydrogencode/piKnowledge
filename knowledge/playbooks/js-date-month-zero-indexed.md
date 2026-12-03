title: Remember JavaScript's Date month is zero-indexed
keywords: javascript date month zero index, ocak ayi sifir, tarih hesaplama hatasi
1. Check the month value you're passing to or reading from a Date object.
2. Remember that January is represented as 0 and December as 11.
3. Add or subtract 1 explicitly when converting between a human-readable month and the Date object's internal value.
4. Write a small test confirming date math behaves as expected before relying on it elsewhere.
Pitfalls: treating the Date object's month value as 1-indexed, matching how humans normally think about months, is one of the most common date-related bugs in JavaScript.
