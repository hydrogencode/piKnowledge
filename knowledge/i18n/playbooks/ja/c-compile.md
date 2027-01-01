source: b5dd688dae4e
タイトル: CおよびC++プログラムのコンパイル
keywords: c programı, c++, gcc, g++, derle, compile, make, cmake
1. build-essentialをインストールし、gcc -O2 -Wall file.c -o progでコンパイルします。
2. Makefileがあるプロジェクトはmakeを実行し、CMakeの場合はcmake -B buildを実行してからcmake --build build -j4を実行します。
3. 不足しているヘッダーは-devパッケージ（例: libssl-dev）としてインストールします。
4. メモリ不足を避けるため、RAMが少ないPiでは-j2を使用してください。
落とし穴: 1 GBのPiでmake -jの値を高くしすぎること、-devパッケージの不足。
