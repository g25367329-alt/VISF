# Briana Native Dance 0.2.4 (test preview)

Requires GTA VI 1.0.2.1 / Briana Complete v8 and Hotfix 0.2.2 or newer. Back up and replace only mods/briana_emotes.dll. BBC core, wardrobe and Salon Plus are not modified.

Tab > DANCE > Jason VIP: 25 unique pairs, including the seven existing legacy variants and all 18 native JOH Jason catalogue pairs (8–25). The two original rhythm loops repeat; all other JOH pairs run once. The last two are animation-only clothing transitions; no outfit changes are performed. R stops, F advances while active.

Native JOH playback reads both role initial mover transforms at runtime and uses a common world origin with native extraction and kinematic flags, following the VISF native-origin path. Floor and seat surfaces are probed within documented upstairs booth limits; known VISF booth heights are fallback values. An invalid mover result aborts rather than guessing a start. The origin-height convention is inferred from VISF pole code, not validated on these particular clips. Mod Settings > Briana Dance > JOH scene height adjusts both roles, default 0. Legacy Jason seat height remains unchanged; previous JOH spacing is obsolete.

Source: RAGE Tools / vi-data (xboxsx-930) clip name and duration metadata, and VISF strip_club.rs, furniture.rs, rva.rs, escort.rs. No animation files or keyframes included. The game was not run on the build host. Diagnostic: logs/briana-dance.log, look for JOH native origin or rejected mover positions. Restore the backed-up DLL to roll back.
