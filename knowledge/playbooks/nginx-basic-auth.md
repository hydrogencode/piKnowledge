title: Password-protect a web page
keywords: şifreli sayfa, basic auth, nginx şifre
1. Create a password file with htpasswd (apache2-utils) and add auth_basic lines to the nginx location.
2. Use HTTPS so the password is not sent in clear text.
Pitfalls: basic auth over plain HTTP.
