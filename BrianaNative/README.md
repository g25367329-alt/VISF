# Briana Native Dance 0.2.6 (test preview)

Requires GTA VI 1.0.2.1 / Briana Complete v8 and wardrobe Hotfix 0.2.2 or newer. Back up and replace only mods/briana_emotes.dll. BBC core, wardrobe and Salon Plus are not modified.

Tab > DANCE: 169 unique solo references and 25 existing paired references. New compared to 0.2.4: 149 solo references (11 previously prepared base variants, 120 ambient dance variations, and 18 Jack of Hearts floor dancer base/flourish clips). Use Left/Right in the wheel or F during playback. R stops. Finite variations stop after their verified catalogue duration; base loops continue. The existing Jason VIP category order is retained.

The JOH paired path uses a cushion-relative anchor, relative initial mover transforms and ordinary tasks after resetting the two actors' old tasks. This avoids combining manual positioning with explicit scene origin extraction. Logs record the target and observed Z. The implementation is an experimental correction, not an in-game confirmation. Mod Settings > Briana Dance > JOH scene height adjusts the target; legacy height setting remains unchanged.

Metadata source: ragetools/vi-data, xboxsx-930, clip_stand.json and clip_businesses.json. No animation assets included. The new floor moves come from the actual JOH floor dancer dictionary. The N1N private-dance dictionary contains escorts/entry/exit/timeout sequences rather than standalone dance loops, so these are excluded. Generic club routines are not asserted to be N1N-exclusive. Prop-dependent pole/cage choreography and new multi-actor scenes are not added as unanchored clips. Some old entries remain experimental.

Logs: logs/briana-dance.log. Visual gameplay not verified on the CI runner. Restore backed-up DLL to roll back.
