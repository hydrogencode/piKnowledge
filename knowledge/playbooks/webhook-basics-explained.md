title: Understand how webhooks notify your app of events
keywords: webhook nedir, event bildirimi http, polling yerine webhook, otomatik tetikleme
1. Register a URL with the external service that should receive event notifications.
2. The service sends an HTTP request to that URL whenever a relevant event occurs.
3. Your endpoint should respond quickly and process the event afterward, to avoid timeouts.
4. Verify the request's signature if the service provides one, to confirm it's genuinely from that service.
Pitfalls: a webhook endpoint that takes too long to respond can cause the sending service to treat the delivery as failed and retry it.
