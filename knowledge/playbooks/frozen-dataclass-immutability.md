title: Catch accidental mutation with a frozen dataclass
keywords: frozen dataclass kullanimi, degistirilemez veri sinifi, yanlissiz mutasyon onleme
1. Add frozen=True to the dataclass decorator when defining the class.
2. Attempt to change a field on an existing instance to confirm it now raises an error.
3. Use frozen dataclasses for values meant to represent a fixed, unchanging record.
4. Create a new instance with updated values instead of trying to mutate an existing frozen one.
Pitfalls: trying to mutate a frozen dataclass instance in code that assumed mutability raises a runtime error rather than failing silently, which is usually the point but can surprise existing code.
