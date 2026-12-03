title: Inspect stored data with the Application tab
keywords: devtools application tab, cookie local storage inceleme, saklanan veri gorme
1. Open developer tools and switch to the Application tab.
2. Browse stored cookies, local storage and session storage for the current page.
3. Check cached service worker data in the same tab if the page uses one.
4. Clear specific storage entries directly from this tab when testing a fresh state.
Pitfalls: forgetting that cleared storage here doesn't necessarily clear data cached by a still-active service worker separately.
