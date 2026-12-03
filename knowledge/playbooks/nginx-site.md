title: Serve a website with nginx
keywords: nginx, web sunucusu, web server, site yayınla, host website, static site, statik site
1. Install with sudo apt install nginx; it serves /var/www/html on port 80 at once.
2. Put a site in its own folder and a server block in /etc/nginx/sites-available/NAME, then link it into sites-enabled.
3. Always test the config with sudo nginx -t before sudo systemctl reload nginx.
4. Check from the Pi with curl -I against localhost port 80 and from another device with the Pi's address.
5. Logs: /var/log/nginx/error.log.
Pitfalls: reloading with a broken config; the default site catching requests meant for a new site.
