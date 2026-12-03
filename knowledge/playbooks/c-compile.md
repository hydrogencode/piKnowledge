title: Compile C and C++ programs
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. Install build-essential; compile with gcc -O2 -Wall file.c -o prog.
2. For projects with a Makefile run make; with CMake: cmake -B build then cmake --build build -j4.
3. Install missing headers as -dev packages (for example libssl-dev).
4. Use -j2 on Pis with little RAM to avoid running out of memory.
Pitfalls: make -j too high on 1 GB Pis; missing -dev packages.
