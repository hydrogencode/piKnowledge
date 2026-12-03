title: Call web APIs with curl
keywords: curl api, post isteği, json gönder
1. curl -sS -X POST -H 'Content-Type: application/json' -d '{...}' URL; add --fail to catch errors.
Pitfalls: secrets in shell history.
