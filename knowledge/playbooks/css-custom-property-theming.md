title: Centralize values with CSS custom properties
keywords: css custom property kullanimi, tek yerden tema degeri, css variable
1. Define a custom property on a parent element, often :root for global values.
2. Reference it elsewhere in your stylesheet using the var function.
3. Change the single defined value to update every place that references it.
4. Use JavaScript to read or update a custom property dynamically if needed for theming.
Pitfalls: defining the same visual value repeatedly across many rules instead of a single custom property makes a later design change require updating many separate places.
