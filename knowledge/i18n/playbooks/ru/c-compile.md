source: b5dd688dae4e
title: Компиляция программ на C и C++
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. Установите build-essential; компилируйте с помощью gcc -O2 -Wall file.c -o prog.
2. Для проектов с Makefile запустите make; для CMake: cmake -B build, затем cmake --build build -j4.
3. Устанавливайте недостающие заголовки как -dev пакеты (например, libssl-dev).
4. Используйте -j2 на Raspberry Pi с малым объемом оперативной памяти, чтобы избежать её нехватки.
Pitfalls: слишком высокое значение -j для make на Raspberry Pi с 1 ГБ ОЗУ; отсутствие -dev пакетов.
