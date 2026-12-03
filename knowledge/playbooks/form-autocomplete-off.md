title: Disable browser autofill on sensitive form fields
keywords: form autocomplete off, otomatik doldurma kapatma, hassas alan formu, tarayici hatirlamasin
1. Set the autocomplete attribute to off on the input element in the HTML form.
2. Apply it specifically to fields that shouldn't be remembered, like one-time codes.
3. Test in more than one browser, since support for this attribute varies.
4. Combine with proper server-side validation, since autocomplete only affects the browser's UI behavior.
Pitfalls: some modern browsers ignore autocomplete=off for login fields specifically, for usability reasons.
