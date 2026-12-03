title: Build faster sites with a static site generator
keywords: static site generator kullanimi, onceden olusturulmus html, hizli basit site
1. Write content in simple source files, often markdown, following the generator's expected structure.
2. Run the generator's build command to produce plain HTML files ready to serve.
3. Deploy the generated files to any basic web host, since no server-side processing is needed per request.
4. Rebuild and redeploy whenever content changes, rather than editing live files directly.
Pitfalls: editing the generated HTML output directly instead of the source files means those changes disappear on the next build.
