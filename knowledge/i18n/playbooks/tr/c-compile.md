source: b5dd688dae4e
title: C ve C++ programlarını derle
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. build-essential paketini kurun; gcc -O2 -Wall file.c -o prog komutuyla derleyin.
2. Makefile içeren projeler için make komutunu çalıştırın; CMake için: cmake -B build ve ardından cmake --build build -j4 komutlarını kullanın.
3. Eksik başlık dosyalarını -dev paketleri olarak kurun (örneğin libssl-dev).
4. Bellek yetersizliğini önlemek için RAM'i düşük Pi modellerinde -j2 kullanın.
Pitfalls: 1 GB RAM'li Pi modellerinde make -j değerinin çok yüksek olması; eksik -dev paketleri.
