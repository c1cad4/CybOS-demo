[**◈ C1CAD4**](https://github.com/c1cad4)　/　`SYSTEM`　/　`DESKTOP BETA`

# cybOS Desktop

**Run cybOS on macOS or explore its interface in a browser.**

**Native** · Follow the [macOS setup guide](NATIVE_INSTALL.md). The Rust/egui app keeps local SQLite state and supports proximity discovery over LAN and Bluetooth. See [readiness notes](PRODUCT_READINESS.md) before testing with real peers.

**Preview** · Open [index.html](index.html) in a browser. The prototype loads p5.js from a CDN. Use the native build to test device integration.

**Rust checks**

```sh
cargo check --locked
cargo test --locked
```

---

[Entry point](src/main.rs) · [Architecture](ARCHITECTURE.md) · [Changes](CHANGELOG.md) · [Workspace](https://github.com/c1cad4/cybOS)
