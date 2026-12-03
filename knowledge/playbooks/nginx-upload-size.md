title: Allow bigger uploads
keywords: dosya yükleme boyutu, 413 hatası, client_max_body_size
1. Set client_max_body_size 100M in nginx and the matching limit in the app.
Pitfalls: only changing one side.
