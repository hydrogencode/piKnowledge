title: Choose controlled or uncontrolled React form inputs deliberately
keywords: react controlled uncontrolled input, form state yonetimi, dogru yaklasimi secme
1. Use a controlled input when you need the component's state to always reflect the input's current value.
2. Use an uncontrolled input with a ref when you only need the value at submission time.
3. Avoid mixing both approaches for the same input, which can cause confusing behavior.
4. Pick controlled inputs by default for most forms, reserving uncontrolled for simpler, less interactive cases.
Pitfalls: switching an input between controlled and uncontrolled during its lifetime, such as going from undefined to a defined value, triggers a React warning and inconsistent behavior.
