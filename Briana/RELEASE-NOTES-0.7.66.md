## Briana Complete on BBC Mods 0.7.66

**Windows x64 test release.** This ports the published Briana Complete v8 source to the universal BBC Mods 0.7.66 payload, not the standalone VISF loader. The previous [Briana Complete v8 release](https://github.com/g25367329-alt/VISF/releases/tag/briana-complete-v8) remains available for rollback.

- Briana in the existing female story slot, with Jason as the other playable protagonist.
- Briana's wardrobe, eight private outfit slots, independent Salon Plus cosmetics, and supported English/Russian UI aliases.
- Upstream saved-outfit and wear-retry behavior, plus the original BBC 0.7.66 VISF code.
- No separate Briana Native Dance DLL or related patch. Mandy/Vicki remain wardrobe sources; they are not selectable protagonists in Duo mode.

### Install / roll back

1. Close the game and back up your existing `bbc_mods.dll`, `mods/salon_plus.dll`, configurations and saves.
2. On a compatible existing BBC Mods installation, replace only those two DLLs from the Windows x64 ZIP. The package does not include a loader or game assets. The optional `briana-ui.ini` does not need to replace an existing configuration.
3. Test on a separate save: switching Jason ↔ Briana, the CLOTHES wheel, saving/reloading an outfit, and Salon Plus persistence.
4. To roll back, close the game and restore the old DLLs. If you did not previously have Salon Plus, remove only the newly installed `mods/salon_plus.dll`. Preserve saves and INIs.

### Validation

The packaged DLLs are built on the GitHub Actions Windows runner after Rust tests. This is **not** a GTA playtest or a guarantee for other game builds and mod combinations. See the run and SHA-256 manifest for provenance. The corresponding source archive and patch retain upstream GPL notices.
