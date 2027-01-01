source: b5dd688dae4e
title: C- und C++-Programme kompilieren
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. Installieren Sie build-essential; kompilieren Sie mit gcc -O2 -Wall file.c -o prog.
2. Führen Sie für Projekte mit einem Makefile make aus; mit CMake: cmake -B build und dann cmake --build build -j4.
3. Installieren Sie fehlende Header als -dev-Pakete (zum Beispiel libssl-dev).
4. Verwenden Sie -j2 auf Pis mit wenig RAM, um zu vermeiden, dass der Speicher ausgeht.
Pitfalls: make -j zu hoch auf 1 GB Pis; fehlende -dev-Pakete.
