title: Simplify default value logic with dict.setdefault
keywords: dict setdefault kullanimi, varsayilan deger ekleme, python sozluk kisayolu
1. Call setdefault on a dictionary with a key and a default value.
2. If the key already exists, its current value is returned unchanged.
3. If the key is missing, it's inserted with the default value, which is then returned.
4. Use this instead of writing a separate explicit if-check before accessing the key.
Pitfalls: setdefault always evaluates the default value argument even when it isn't needed, which matters if that default is expensive to compute.
