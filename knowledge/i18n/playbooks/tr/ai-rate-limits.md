source: cce2630015e1
title: API istek sınırlarını yönetme
keywords: rate limit api, istek sınırı model
1. Geri çekilme (backoff) ile yeniden dene, istekleri kuyruğa al, biri kullanılamadığında yedek bir modele geç.
Tuzaklar: hatalardan sonra sürekli zorlama.
