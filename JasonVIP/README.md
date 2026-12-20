# Briana Dance 0.2.0 — Jason VIP preview
Optional plugin for Briana Complete v8. Close the game and replace only mods/briana_emotes.dll. Keep a backup of version 0.1.0. Do not load Lucia Emotes alongside this wheel.

Play the female protagonist in free roam with Jason already present. Go upstairs at Jack of Hearts, within 4 m of an empty VIP chair with Jason within 6 m of you and 7 m of the seat on your floor. Avoid running club shifts or other dance controllers at the same time. Hold Tab/LB, use Q/RB to reach DANCE, select Jason VIP, cycle with arrows or LT/RT and release. Stop Dance or move to stop. Stop before switching protagonists. No new NPCs or chairs are created. Only the two mapped upstairs seats are supported.

The 20 earlier references remain available. Club Twerk Groove is now in Club Mix. Seven paired routines use matching female and seated male clips from the upstream club catalogue. Both roles are requested in one tick. Visual timing, seat alignment, AI interruptions and return positions need in-game testing. The plugin briefly moves both actors to the seat and attempts to restore their positions when stopped nearby. It does not freeze actors or remove Jason from his group. Check logs/briana-dance.log for Jason VIP messages.

To roll back, exit and restore the old plugin. No change to bbc_mods.dll or salon_plus.dll is required.
GPL-3.0-or-later. Based on fxceless/bbc-mods 0fb42c4b734c1c37f537e707c4c77f1c588618e5 (Lucia Emotes, intimacy strip_club and rva helpers). Source patch included. No game animation assets included.

## 0.2.1 recovery
The submitted 0.2.0 log confirmed wheel selection, but timed out before dispatch. Animation streaming now runs on native-lock releases independently of the wheel tick and tracks the requesting script handler. The movement cancel waits for successful dispatch and fresh input after neutral. Handler and streaming deadlines are separate. See logs/briana-dance.log for each stage. The game has not been tested with this recovery build.