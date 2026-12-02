source: a10f0dca3e14
titre: Images : créer, modifier, convertir
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. Pillow (python3-pil) pour dessiner, recadrer et ajouter du texte ; ImageMagick (convert ou magick) pour des modifications rapides en ligne de commande.
2. Vérifiez d'abord la taille (identify FILE ou Image.open().size) afin que les recadrages et les positions restent à l'intérieur de l'image.
3. Redimensionnez en conservant le rapport d'aspect ; pour les miniatures, 1280x720 est la taille courante pour YouTube.
4. Texte sur les images : utilisez un vrai fichier de police TTF et un contraste suffisant (contour ou une boîte sombre derrière un texte clair).
5. Regardez le résultat (affichez l'image) avant de dire que c'est terminé.
Pièges : la commande import d'ImageMagick prend des captures d'écran et peut se bloquer sans écran ; les très grandes images consomment beaucoup de mémoire sur un Pi.
