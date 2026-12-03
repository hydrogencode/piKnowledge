title: Build for the Pi on a faster PC
keywords: cross compile, çapraz derleme, arm için derle, build on pc
1. Go and Rust cross-compile easily (GOARCH=arm64, rust target aarch64-unknown-linux-gnu).
2. For C/C++ use a cross toolchain or build inside an arm64 container with QEMU.
3. Copy the binary to the Pi and test there.
Pitfalls: library version mismatches with the Pi's system.
