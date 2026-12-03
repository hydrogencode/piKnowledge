title: Fix 404s on direct links with SPA server fallback
keywords: spa routing server config, direct link 404 sorunu, fallback index html
1. Recognize that client-side routing in a single-page app only works once the app's JavaScript loads.
2. Configure the server to redirect all unmatched paths to the app's main entry file.
3. Let the client-side router take over from there and render the correct view for that path.
4. Test by directly navigating to a deep link URL, not just by clicking through the app itself.
Pitfalls: a single-page app that works fine when navigated within the app can still 404 on a direct link or page refresh if the server isn't configured with this fallback.
