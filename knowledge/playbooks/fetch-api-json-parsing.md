title: Parse a fetch response body explicitly
keywords: fetch api json parse, response body okuma, javascript http istek
1. Call fetch with the target URL to get a promise resolving to a response object.
2. Call .json() on that response to get a second promise resolving to the parsed data.
3. Await or chain both steps, since fetch alone doesn't automatically parse the body.
4. Check response.ok before parsing, since fetch doesn't reject on an HTTP error status by itself.
Pitfalls: assuming fetch automatically parses JSON or rejects on a 404 response is a common surprise coming from libraries that behave differently.
