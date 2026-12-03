title: Console text looks wrong
keywords: konsol karakter, terminal bozuk, garip karakterler, console font
1. Set a UTF-8 locale and a console font that supports the needed letters (dpkg-reconfigure console-setup).
2. In SSH, the client terminal must use UTF-8 too.
Pitfalls: mixed encodings.
