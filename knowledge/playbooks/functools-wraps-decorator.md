title: Preserve function identity with functools.wraps
keywords: functools wraps kullanimi, decorator isim koruma, python decorator yazimi
1. Import wraps from functools when writing a decorator function.
2. Apply @wraps(func) to the inner wrapper function, passing in the original function.
3. This preserves the original function's name, docstring and other metadata after wrapping.
4. Skip this only for throwaway decorators where metadata genuinely doesn't matter.
Pitfalls: a decorator without functools.wraps makes every wrapped function appear to have the same generic name, breaking introspection and debugging tools.
