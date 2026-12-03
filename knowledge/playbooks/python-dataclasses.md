title: Structure data with dataclasses
keywords: dataclass, python sınıf, veri yapısı python
1. @dataclass gives init, repr and comparison for free; use field(default_factory=list) for lists.
2. asdict() turns one into a dict for JSON.
Pitfalls: mutable default arguments.
