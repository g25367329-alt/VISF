# Build and source verification

Rust stable, Windows x64 (MSVC toolchain), Git. No game files are required to compile.

```powershell
git clone https://github.com/fxceless/bbc-mods.git upstream
Set-Location upstream
git checkout --detach 0fb42c4b734c1c37f537e707c4c77f1c588618e5
git apply --check ../patches/brianna-v0.7.58.patch
git apply ../patches/brianna-v0.7.58.patch
git diff --check
cargo test --lib --manifest-path Cargo.toml briana_name_tests
cargo test --lib --manifest-path Cargo.toml briana_image_tests
cargo test --lib --manifest-path mods/undress-wardrobe/Cargo.toml
cargo build --release --manifest-path payload/Cargo.toml
cargo build --release --manifest-path mods/salon-plus/Cargo.toml --target-dir salon-target
```

Artifacts: `payload/target/release/bbc_mods.dll` and `salon-target/release/salon_plus.dll`.

The public release preserves the exact DLLs from the successfully tested CI run 50555132194 (not a fresh, potentially different build). SHA-256:

- bbc_mods.dll: `68d8fa891d2e5c8928629d5573dcf430d965825ca56bf068447403d1c2898e84`
- mods/salon_plus.dll: `279dbb197a610bad147d0006f5afc34e3efbced0a03dadbd67a46fbcc6861bbb`
- LF-normalized source patch: `70c67de6f0383befc6282bbade9c7da42e3464396f778a243f6f85b8faffb117`

The corresponding source ZIP is generated from the exact upstream tree plus this patch, retaining upstream notices.
