source: a4d86cf44c29
title: Découvrez pourquoi le démarrage est lent
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. Temps total : systemd-analyze ; unités les plus lentes : systemd-analyze blame | head -20.
2. Chaîne d'attente : systemd-analyze critical-chain.
3. Causes courantes : attente réseau (NetworkManager-wait-online), montages échoués, cartes SD lentes.
4. Désactivez les services dont l'utilisateur n'a pas besoin avec sudo systemctl disable NAME, après avoir vérifié leur rôle.
Pièges : désactiver des services nécessaires au bureau ou à l'agent.
