# Resume version 3 here
Paused 27 December 2026, 12:40, because Solomon's usage ran out. All agents were stopped on purpose; nothing is running. Solomon's build request still holds: work on until the changelist is done. Solomon said nothing about the film since; they have not seen version 3 yet.

**Fixed rules of this build:** draft settings only (`edit/quality.json` = "draft") until Solomon says so, not even at the end. Nothing in `out/check` is deleted. Every new or changed scene through the gauntlet; look at the pictures yourself. Sound stays temporary. Commit often. Running jokes end in the mending and on the last page. No pull request unasked.

## Where the film stands
- **Playable film:** `out/film/v3_pause.mp4` (all finals of the pause); before it `v3_rough3.mp4` (10:40), the one the three viewers saw. Only on this laptop.
- 33 of 34 scenes have a draft final in `out/scenes/`. **s38 Two doors has only a stand-in** (first to be dropped if time runs short).
- Diary with all decisions: `history/DIARY_version_3.md`. The three viewers in full: `research/pass3/viewers_rough3.txt`.

## What was cut off in the middle
| scene | state | do next |
|---|---|---|
| s38 | build just begun: `act38.py`, `bake38.py`, `r38.py`, `rig/`; no frames | build (order in its DIRECTOR.md), then two rounds |
| s39 | final of 09:36 = first build, judged once (not clear enough: too long, smeared). Code half changed after it (act39, bake39, r39); the code that belongs to the final is in `out/versions/s39_v3r1` | finish the repair with the FINISHING ORDER |
| s19 | final of 09:34 is whole, judged twice. Code half changed after it; the earlier code is in `out/versions/s19_v3r2` | finish the last repair, but after s18, because its first picture is the last page of s18 (`keep18.py`, final, `join.py`) |
| s34 | final of 09:48 is whole (its second repair was probably done, no report came) | FINISHING ORDER |
| s21 s27 s30 s31 s33 s15 s18 | finishing round had only made its backups (`out/versions/sNN_v3fin_finish`); finals and code are the accepted ones | FINISHING ORDER |
| s32 s35 s36 s40 s16 | finishing round not begun | FINISHING ORDER (s32 after s31) |

The FINISHING ORDER is the last section of each `scenes/sNN/DIRECTOR.md`; the "longest length" there is already the new, shorter one.

## Next steps, in this order
1. `tools/keepawake.ps1` in the background (it had ended).
2. `edit/workflows/finish.js`, args `{"tag":"v3fin","scenes":[{"id":"s21","note":"Draft settings only."}, ...]}`, first s21 s27 s30 s31 s33 s15 s18, then s32 s34 s35 s36 s40 s16, then s39 and s19. The old runs cannot be resumed from a new chat. For s27, s30, s31 add: section 3 of research/pass3/chaos.md replaces some acting rules; run tools/chaos.py on the final. Beside it `edit/workflows/gauntlet.js` for s38: `{"id":"s38","rounds":2,"new":true,"blender":true}` plus `pass` and `critique` (see the head of the file). About nine agents side by side.
3. Set the new lengths in `edit/film.json`; every length must equal its final (`edit/film.py times`).
4. New rough cut, look at it, `edit/workflows/view_film.js` once more (Solomon's points are the numbered list in docs/SOLOMON.md, second critique). Known break: the Compass lies on the floor at the end of s09 and is in his fist at the start of s26.
5. Hidden events, as many as fit, whole or not at all.
6. `tools/lengths.py`, `edit/workflows/temp_sound.js`, `audio/mix.py`, `tools/joins.py`, `tools/credits.py`. s26 to s40 have empty cue files; cue times moved in s01 to s24, s15, s16, s18, s19 (lists in the NOTES.md). The goose by Robert Jacob Gordon (Rijksmuseum RP-T-1914-17-342) needs a credit line.
7. Version 3 at draft settings, docs/HANDOFF.md, docs/SCENES.md, history, memory, commit. Report to Solomon: whole film, list of changes, what is still weak, and the three open questions in HANDOFF.

## Decided, do not reopen
Opening keeps its length; the angel scene (s13) too; the Geometer's lines (s16) are not shortened; s04 and the calm farmyard at the start of s28 stay; the Fool need not be in s34; the additions in s24 are accepted; in s15 the Marotte is only a drawing that does not answer.

## Still weak (for the report)
Fear: most demons are funny rather than frightening. 6:33 to 8:32 has many wonders in a row. s30 and s15 were not clear to strangers (repaired since, not tested again). The blind critic mostly prefers the old paintings. s06: one oval shadow between his feet (1.4 to 7.75 s), leaf jumps at 20.75 s. s07: the glow that calls him is weak on gold.
