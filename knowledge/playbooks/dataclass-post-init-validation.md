title: Validate data right after creation with __post_init__
keywords: dataclass post_init kullanimi, olusturma sonrasi dogrulama, ek hesaplama alan
1. Define a dataclass as usual with its typed fields.
2. Add a __post_init__ method that runs automatically right after the generated __init__ finishes.
3. Use it to validate field values or compute a derived field based on the others.
4. Raise an exception inside __post_init__ if the provided values don't meet your validation rules.
Pitfalls: relying only on type hints without __post_init__ validation means a dataclass can be created with values that are the right type but still logically invalid.
