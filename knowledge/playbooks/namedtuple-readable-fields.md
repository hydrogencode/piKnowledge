title: Add readable field names with namedtuple
keywords: namedtuple kullanimi, okunakli tuple alanlari, python veri yapisi basit
1. Import namedtuple from collections and define a new type with field names.
2. Create instances by passing values positionally or by keyword, just like a function call.
3. Access fields by name instead of a numeric index, making the code more self-explanatory.
4. Use namedtuple for simple immutable records where a full class would be overkill.
Pitfalls: namedtuple instances are immutable, so trying to change a field after creation raises an error instead of silently working.
