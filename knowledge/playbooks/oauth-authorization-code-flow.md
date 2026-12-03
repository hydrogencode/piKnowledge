title: Understand OAuth's authorization code flow
keywords: oauth authorization code flow, yetkilendirme akisi, backend client secret
1. The user is redirected to the provider's login and consent screen first.
2. After approval, the provider redirects back with a temporary authorization code.
3. Your backend server exchanges that code for an access token using a client secret.
4. Keep the client secret only on the server, since this flow assumes it never reaches the browser.
Pitfalls: using this flow in a pure frontend app without a backend exposes the client secret, defeating its purpose.
