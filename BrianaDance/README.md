# Briana Dance — Preview 0.1.0

Optional standalone add-on for Briana Complete v8. The stable v8 core, wardrobes and salon are not replaced. Built from the GPL-licensed BBC Mods Lucia Emotes source at 0fb42c4b734c1c37f537e707c4c77f1c588618e5. No game animation assets are included.

## Install / uninstall
Close the game. Keep your existing v8 bbc_mods.dll and salon_plus.dll. Copy mods/briana_emotes.dll into the same mods directory. Do not load the original lucia_emotes.dll at the same time. Disable the existing Pole Dance & Street Twerk setting during the first test to avoid two animation controllers.
Remove only mods/briana_emotes.dll to uninstall, while the game is closed.

## Controls
Play the female protagonist (Briana). Hold Tab (controller LB) to open the existing radial wheel; Q/RB cycles the tabs to DANCE, between ITEMS and CLOTHES. Select a category; left/right or LT/RT cycles its variants; release the wheel to select. Use Stop Dance or move to stop. The existing native prompt may offer next variant. Jason is excluded. Enable Dance Tab and Move to Cancel Dance are in Mod Settings > Briana Dance.

## Catalogue
20 native animation references: standing twerk (3), ground twerk (1), hip-hop (4), Latin (3), stage twerk (5), club sway (3), group twerk (1). Last three categories are experimental: they may depend on stage geometry, props or scene alignment. No props, NPCs or scene assets are spawned. Only the exact requested clip is dispatched; no silent substitution.

## Status
Windows CI checks catalog uniqueness and builds x64. No in-game testing by the author. A successful native dispatch is not proof of visual playback. The log logs/briana-dance.log records the requested dictionary/clip, streaming failure, timeout, dispatch or stop. On unexpected behavior remove the add-on. Do not report experimental clips as visually verified.

Source: https://github.com/fxceless/bbc-mods/tree/0fb42c4b734c1c37f537e707c4c77f1c588618e5/mods/lucia-emotes
License: GPL-3.0-or-later; original notices preserved; source patch included.
