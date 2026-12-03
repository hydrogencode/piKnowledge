title: Make a web page or small website
keywords: html, web page, website, landing page, web sayfası, html sayfası, web sitesi, site yap, portfolio, css, javascript
1. Write one self-contained index.html (CSS in a style tag, JS in a script tag) unless the user asked for more files.
2. Use a clean layout: readable font size, enough spacing, works on a phone width (meta viewport), real content instead of lorem ipsum when the topic is known.
3. Save it where the user will find it (their Desktop or a named folder).
4. Open it in Chromium as the desktop user and take a screenshot; check that text, images and buttons appear correctly.
5. For a page other devices should open, serve the folder with python3 -m http.server 8000 and give the local address.
Pitfalls: images linked from paths that do not exist; text too small; JavaScript errors that leave the page blank (check the browser console).
