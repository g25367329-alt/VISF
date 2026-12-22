# Briana Complete v9 for VISF 0.1.25

Windows x64 preview. The main DLL combines the BBC 0.7.67 host and its existing components with the standalone VISF 0.1.25 module and Briana Complete. The module source, assets and manifest are checked against the standalone tag in CI. The DLL is rebuilt from source. It replaces the existing bbc_mods.dll.

## Install

1. Close the game and launcher. Back up your current bbc_mods.dll, mods/salon_plus.dll, INIs and saves outside the mod directories.
2. Keep the existing working VISF 0.1.25 installation, loader, packs and data. Replace bbc_mods.dll in its current location. Install mods/salon_plus.dll under the existing mods directory, preserving the folder structure. Only these two DLLs are required from this ZIP. Keep one copy of each. Do not load standalone and combined payloads together.
3. Keep your own briana-ui.ini if you have one. The example is optional. No game images or replacement artwork are bundled. The discontinued briana_emotes.dll is not required. Move any leftover copy outside the active mods directory with the game closed.
4. Check logs/visf.log for "Briana Complete v9 | VISF 0.1.25" and logs/character-swap.log for "Duo roster installed". An automatic update of the main DLL can replace this build.

## Verify in game

- Switch between Jason and Briana (cs_briana). The original female story slot and voice remain. Mandy and Vicki are clothing sources only in the roster. The mod does not delete NPCs or edit story saves.
- Check Character Swap, the CLOTHES wheel, native outfits, the extra wardrobe tab and Salon Plus. Select clothing, exit the wardrobe and let the outfit settle before quitting. Reload and verify the same items and variants. Save important looks explicitly in one of eight Briana slots under Mod Settings > Undress.
- Try switching to Jason and back during a reload. Only a verified Briana outfit should be saved. Selecting a native Briana look clears active outfit pins, leaving the eight saved slots intact.
- Check supported English/Russian names and subtitle prefixes. Some text can be cached or use an unsupported UI path. Check VISF camera controls and the Intimacy menu. CI cannot verify in-game placement, persistence or compatibility with other mods.

## Roll back

Close the game. Restore the backed-up main DLL and Salon Plus DLL. If Salon Plus was absent, remove the newly added copy. Restore backed-up settings if needed. Keep wardrobe-pins.ini, briana-outfit-*.ini, character-swap-duo.ini, salon-plus.ini and your saves unless restoring known backups.

## Build and license

GPL-3.0-or-later. See LICENSE. The matching Source ZIP includes the assembled source under src/ and the combined source patch. The patch can also be applied once to a clean fxceless/bbc-mods checkout at c3676311df1e22b8a748a6c520f4ba52953b8de3. The standalone module comes from fxceless/VISF at 0cc2b84e7786a29900968e08cdf11bfa5c71e434. No proprietary game data is required to compile.

From the assembled src/ folder on Windows with Rust 1.100.1 and MSVC, run:

    cargo build --release --target x86_64-pc-windows-msvc --manifest-path payload/Cargo.toml
    cargo build --release --target x86_64-pc-windows-msvc --manifest-path mods/salon-plus/Cargo.toml

The repository workflow uses a shared Cargo target folder and runs library tests before packaging. The bundled patch is already applied in the Source ZIP.
