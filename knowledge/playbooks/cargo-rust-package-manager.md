title: Manage a Rust project with Cargo
keywords: cargo kullanimi, rust paket yoneticisi, proje derleme rust
1. Run cargo new to create a new Rust project with a standard folder structure.
2. Add dependencies to the Cargo.toml file and run cargo build to fetch and compile them.
3. Use cargo test to run the project's test suite.
4. Use cargo run to build and immediately execute the project in one step during development.
Pitfalls: editing the lock file by hand instead of letting Cargo manage it can create a mismatch between declared and actually resolved dependency versions.
