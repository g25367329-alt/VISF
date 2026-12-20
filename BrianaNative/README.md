# Briana Native Dance 0.2.8 — measured seat height (test preview)

Backup and replace mods/briana_emotes.dll only. All 194 existing entries and the 0.2.7 physics stabilization are retained. The 0.2.7 gameplay log confirms unchanged actor roots, so the remaining visual discrepancy is not a root-physics rise. No game animation assets are included.

Calibration: in the same booth, start Jason VIP move 1 (the confirmed working legacy reference) and allow 2 seconds. Then select the JOH entries (8–25). The mod samples the male pelvis bone world position relative to the cushion, uses a median of three stable readings and applies a bounded one-time vertical correction to the male actor only while preserving the original task and physics lock. The reference is session-only and tied to the same companion identity and seat. No adjustment is made on legacy entries or when the reference/readings are unavailable or outside safety bounds. If the scene is switched too quickly, calibration may not complete. Keep both height options at 0.00 m.

Check logs/briana-dance.log for `seat calibration: reference`, `seat calibration: move=`, and `seat calibration result`. If no reference or unstable readings appear, retry the first move and remain in the same booth. Visual correction is experimental; Windows CI verifies compilation and pure logic, not the live game.
