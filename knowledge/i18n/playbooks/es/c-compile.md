source: b5dd688dae4e
título: Compilar programas en C y C++
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. Instala build-essential; compila con gcc -O2 -Wall file.c -o prog.
2. Para proyectos con un Makefile ejecuta make; con CMake: cmake -B build luego cmake --build build -j4.
3. Instala los encabezados faltantes como paquetes -dev (por ejemplo libssl-dev).
4. Usa -j2 en Pis con poca RAM para evitar quedarte sin memoria.
Dificultades: make -j demasiado alto en Pis de 1 GB; paquetes -dev faltantes.
