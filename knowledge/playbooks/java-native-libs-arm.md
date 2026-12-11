title: Java programs that crash on ARM (native libraries)
keywords: java arm hata, lwjgl hata, glfw hata, jna hata, unsatisfiedlinkerror, jar çalışmıyor, java native, java pi
1. A .jar file is cross-platform, but many Java programs bundle native libraries (LWJGL, GLFW, OpenAL, JNA, SWT) built only for x86. On ARM they fail with UnsatisfiedLinkError, "wrong ELF class" or GLFW/LWJGL errors.
2. Use an ARM64 Java: `java -version` should show aarch64. Install openjdk-17-jre or openjdk-21-jre from apt as the program requires.
3. Look for an ARM64 build of the program or a launcher that downloads ARM64 natives. Box64 does not help here, because the Java runtime itself runs natively.
4. If the program lets you choose a library path, point it to ARM64 copies of the same library version (for example from apt: liblwjgl-java, libglfw3, libopenal1) with -Djava.library.path=FOLDER.
5. Start GUI Java programs as the desktop user with DISPLAY=:0, in the background, and read their log or terminal output if the window does not appear.
Pitfalls: assuming a .jar always works on ARM; using an x86 JDK through Box64 (very slow); not reading the error log.
