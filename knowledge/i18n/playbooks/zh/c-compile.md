source: b5dd688dae4e
标题：编译 C 和 C++ 程序
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. 安装 build-essential；使用 gcc -O2 -Wall file.c -o prog 进行编译。
2. 对于带有 Makefile 的项目运行 make；对于 CMake 项目：运行 cmake -B build 然后运行 cmake --build build -j4。
3. 安装缺失的头文件作为 -dev 软件包（例如 libssl-dev）。
4. 在内存较小的树莓派上使用 -j2 以避免内存不足。
陷阱：在 1 GB 内存的树莓派上 make -j 数值过高；缺少 -dev 软件包。
