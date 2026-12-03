title: Simplify Python classes with dataclasses
keywords: python dataclass, basit sinif yazma, otomatik init repr, veri sinifi
1. Import dataclass from the dataclasses module and decorate a class with it.
2. Declare fields as typed class attributes instead of writing an __init__ method by hand.
3. Use field(default_factory=...) for mutable defaults like lists or dicts.
4. Add frozen=True if instances should be immutable after creation.
Pitfalls: dataclasses generate equality by value, which can surprise code that expected identity comparison.
