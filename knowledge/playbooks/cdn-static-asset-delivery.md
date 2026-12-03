title: Speed up global delivery with a CDN
keywords: cdn kullanimi, statik dosya hizlandirma, kullaniciya yakin sunucu
1. Identify static assets like images, scripts and stylesheets suitable for CDN caching.
2. Configure the CDN to pull and cache these assets from your origin server.
3. Serve asset URLs through the CDN's domain instead of directly from the origin.
4. Set cache control headers appropriately so updates propagate within an acceptable delay.
Pitfalls: aggressive caching without a proper cache-busting strategy can leave users stuck seeing an old version of an asset after an update.
