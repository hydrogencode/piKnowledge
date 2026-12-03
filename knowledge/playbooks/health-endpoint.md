title: Health check endpoint
keywords: health check, sağlık kontrolü, healthz, servis kontrol
1. A /healthz route that returns OK quickly lets monitors check the app.
2. Check dependencies (database) briefly if needed.
Pitfalls: heavy checks on every call.
