title: Monitor services with Uptime Kuma
keywords: uptime kuma, servis takip, site calisiyor mu, downtime alert, status page, hizmet izleme
1. Run Uptime Kuma in a container and open its web setup wizard to create the admin account.
2. Add a monitor for each service: pick HTTP, TCP or ping and set the check interval.
3. Attach a notification channel so you get an alert when a monitor goes down.
4. Optionally enable the public status page to share uptime without exposing the admin panel.
Pitfalls: a monitor behind a login page always shows down unless you point it at a public health endpoint.
