title: Run a web app container
keywords: konteyner çalıştır, docker ile site
1. docker run -d --name app -p 8080:80 --restart unless-stopped IMAGE; open it in the browser.
Pitfalls: port already in use on the host.
