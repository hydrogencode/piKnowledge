source: b5dd688dae4e
title: Compiler des programmes C et C++
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. Installez build-essential; compilez avec gcc -O2 -Wall file.c -o prog.
2. Pour les projets avec un Makefile exécutez make; avec CMake: cmake -B build puis cmake --build build -j4.
3. Installez les en-têtes manquants en tant que paquets -dev (par exemple libssl-dev).
4. Utilisez -j2 sur les Pi avec peu de RAM pour éviter de manquer de mémoire.
Pièges: make -j trop élevé sur les Pi de 1 Go; paquets -dev manquants.
