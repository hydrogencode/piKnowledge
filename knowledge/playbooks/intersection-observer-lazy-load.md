title: Lazy-load images with the Intersection Observer API
keywords: intersection observer lazy load, gorunur alana girince yukleme, performans gorsel
1. Create an Intersection Observer watching the images you want to lazy-load.
2. Set each image's real source only once the observer reports it's entering the viewport.
3. Disconnect the observer for an image once it's been loaded, to avoid unnecessary future callbacks.
4. Compare page load performance before and after adding lazy loading for images below the fold.
Pitfalls: forgetting to disconnect the observer after an image loads keeps unnecessary callbacks firing for elements that no longer need watching.
