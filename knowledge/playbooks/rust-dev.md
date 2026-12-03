title: Rust on a Raspberry Pi
keywords: rust, cargo, rustup, rust derle, rust program
1. Install with rustup (official installer, downloaded and read first) or Debian's rustc and cargo packages.
2. Build with cargo build --release; first builds are slow on a Pi.
3. Add swap if linking runs out of memory.
Pitfalls: out of memory while compiling big crates.
