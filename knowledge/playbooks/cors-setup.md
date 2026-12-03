title: Allow a web page to call an API (CORS)
keywords: cors, cross origin, api erişim hatası, access-control
1. Send Access-Control-Allow-Origin for the specific site, not everything, when credentials are used.
2. Handle OPTIONS preflight requests.
Pitfalls: allowing all origins with cookies.
