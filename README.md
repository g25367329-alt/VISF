# Briana Complete v8

**Unofficial character replacement extension for BBC Mods 0.7.58 (Windows x64).**

Play the female story protagonist as the original `cs_briana` character while keeping Jason as the other playable protagonist. Briana uses the game's existing female protagonist slot, not a third playable slot. The mod is intended for single-player free roam, especially after completing the story.

## Download

- [Briana Complete v8 release](https://github.com/g25367329-alt/VISF/releases/tag/briana-complete-v8)
- [Windows x64 ZIP](https://github.com/g25367329-alt/VISF/releases/download/briana-complete-v8/BBC-Mods-0.7.58-Briana-Complete-v8-Windows-x64.zip)
- [Source patch](patches/brianna-v0.7.58.patch)
- The release includes the matching patched source archive and SHA-256 checksums.

## Features

| Feature | Behavior |
| --- | --- |
| Correct character identity | Uses the story NPC `cs_briana` (not the similarly named dating-app NPC). |
| Jason + Briana duo | Automatically dresses the existing female protagonist slot as Briana. Jason remains unchanged. |
| Native gameplay | Retains the female protagonist's movement, gameplay interactions, original voice, story state and existing relationship animations. |
| Wardrobe | Supports native Briana outfits, the CLOTHES wheel and cross-character wardrobe pieces. Mandy and Vicki remain wardrobe sources, not selectable protagonists in Duo mode. |
| Outfit presets | Eight personal save/load slots for Briana. |
| Salon Plus | Independent Briana hair and grooming persistence. |
| Interface name | English and Russian exact-label replacement, including Lucia, Lucia Caminos, Jason and Lucia, and corresponding localized labels. |
| Phone | Presentation-only name aliases for supported Contacts and WhatUp! labels, including the registered Jason-to-Lucia contact. Contact IDs, conversation state and saves are not changed. |
| Subtitles | Supported standalone speaker names and leading Lucia/Лусия speaker prefixes can be displayed as Briana/Бриана, without changing the dialogue body or voice. |
| Portraits | The author’s in-game test showed that native portraits can refresh after a hairstyle change. This release does not force replacement of the small switch portrait. |
| Optional UI images | Explicit tile-ID to local BMP replacement and diagnostic capture. No texture IDs are guessed, and no UI image is replaced by default. |

## Requirements and compatibility

- Existing BBC Mods **0.7.58** installation and a compatible Windows x64 game/runtime environment.
- Development target: title executable build **1.0.2.1**. The author's reported game test used VODKA 0.8.1.
- The extension checks known executable signatures; unsupported hooks can be skipped. Other runtime versions, loaders, mod combinations and storefront builds are not independently validated.
- WorldSmith was used by the author; this extension does not alter its files. Broad compatibility is not guaranteed.
- This is a replacement BBC Mods payload, **not** a standalone game or official release. Do not mix multiple incompatible `bbc_mods.dll` versions.
- The game, game executable, original character models, original game artwork, audio files and save files are not included. No game assets are extracted or distributed.

## Installation

1. Close the game completely.
2. Back up your existing `bbc_mods.dll`, `mods/salon_plus.dll`, mod INI files and save files.
3. Extract the release ZIP. Replace `bbc_mods.dll` in your existing BBC Mods installation (normally beside the loader executable).
4. If you already have the working Briana Salon Plus from v4–v8, you may retain it. Otherwise copy the included `mods/salon_plus.dll` to the mods folder.
5. Start the game, load your save and switch between Jason and Briana. The mod defaults to the duo configuration.
6. In **Pause Menu → Mod Settings → Briana Identity**, leave **Briana interface name** enabled for the English/Russian aliases. Restart after changing that setting to clear cached UI text.

Existing saves and existing wardrobe presets should be kept. The mod does not create a new gameplay slot or change your story completion.

## First-use checks

- Switch in both directions. Jason must remain Jason and the female slot must display Briana.
- Check the character selector, full-name statistics, Contacts / WhatUp! and subtitle speaker labels.
- Change a hairstyle in the salon if the small portrait still displays Lucia; the author reported that this refreshed the native icon.
- Check outfit selection and save/load presets, and verify that the original voice and animations still work.

## Optional UI image mapping (advanced)

The image hook is opt-in by explicit mapping. The exact stock loading-screen and progress texture IDs are not known yet.

1. Copy the supplied `briana-ui.ini` next to the loader; set `trace=on`.
2. Run the game and open the affected screen. Use **Capture UI texture IDs** in Mod Settings to start another capture if needed.
3. Inspect `logs/briana-ui-tiles.log`; confirm the exact tile ID before configuring any replacement.
4. Put your own uncompressed 24/32-bit BMP, up to 4096 × 4096, in the `briana-ui/` folder. Add a mapping of the form `0xCONFIRMED_ID=filename.bmp` in the INI, using an actual verified ID, not this placeholder.
5. Restart the game. Remove the mapping or disable **Custom UI images** and restart to restore the stock image.

Some screens may use a rendering path that does not pass through this loader. No loading artwork or progress portrait replacement is claimed as completed.

## Recovery / uninstall

- Fully close the game and restore the backed-up `bbc_mods.dll` and, if replaced, `mods/salon_plus.dll`.
- Alternatively, the Duo configuration supports `mod=off` in `character-swap-duo.ini` to restore the native character appearance; restart to clear cached interface aliases.
- Do not delete the original game files, saves or existing outfit presets.
- For diagnosis, check `logs/character-swap.log` and `logs/briana-ui-tiles.log`. Use the source and build version below when reporting an issue.

## Validation status

- **Author-reported in-game test:** v8 worked for the author. Prior tests also confirmed the correct model, native portraits, free-roam and cutscene appearances, wardrobe and original gameplay interactions. This is a user report, not a comprehensive independent playtest.
- **Automated Windows build:** 13 Rust tests passed (4 text/identity, 2 UI image mapping/parser, 7 Character Swap). Both PE x64 DLLs and their checksums were verified.
- **Unconfirmed:** exact loading-screen/progress image mappings, every subtitle rendering path, other languages beyond English/Russian, all save states and every third-party mod combination.

Build [#50555132194](https://github.com/g25367329-alt/VISF/actions/runs/50555132194), source patch commit `22f5d175310fbeaab9fb323b93cd547b0eeb3e53`.

## Source and build

Based on [fxceless/bbc-mods](https://github.com/fxceless/bbc-mods) 0.7.58, pinned upstream commit [0fb42c4](https://github.com/fxceless/bbc-mods/tree/0fb42c4b734c1c37f537e707c4c77f1c588618e5). See [BUILD.md](Briana/BUILD.md) and the [patch](patches/brianna-v0.7.58.patch).

GPL-3.0-or-later; upstream copyright and license notices are retained. The source archive includes the corresponding patched source; the release packages do not contain the base game or its extracted assets.

Credits: fxceless and BBC Mods contributors, Sweet-Victory / Protagonist Swap, the upstream Salon Plus and wardrobe contributors. This is an unofficial community extension, not affiliated with or endorsed by Rockstar Games or Take-Two. All game trademarks belong to their respective owners.
