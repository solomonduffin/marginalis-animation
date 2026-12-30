# s23 November, the yard: what this scene is for
The poor side of the same good world: cold air, hard work, and still something to look up to. The only loud and quick moment of the four calm pictures.

**Feeling:** steady work, then a small wonder.
**Faces:** the painted ones. They only tilt.

**The pictures that carry it**
1. Two men beating straw in turn, golden straw jumping (0.75 to 3.0).
2. The hard blow, and the first three pigeons go up (3.75 to 3.9).
3. The flock over the yard, two men standing and looking (5).
4. The last white pigeon sits down alone (7.5).

**Must not be lost:** one action (the blow) and one answer (the wings); everybody else is still. Solomon asked for this kind of picture in the first critique ("more pretty European daily life scenes", "living in them a bit longer"); they have not yet said anything about this one. Rules of the director for all four calm pictures: nobody in danger, no Fool, one small event, rest at both ends, the camera only leans in, painted heads stay.

longest length 8.5 s (limit of round 1; the next brief may change it)

# ORDER FOR VERSION 3 (27 December 2026). It outranks everything above it.
**Why:** Solomon: "the people sort of barely move or just stand there", "I want more happening. Not crazy busy and chaotic, just more dynamic", "I love the birds". They like the scenes and the length.
**What:** the living version in research/pass3/opening.md, section 4, the part about this scene, with its table of times, its known limits and what was already tried and was bad. **The rule:** people work in endless cycles, each with their own rhythm, nobody freezes when his one gesture is done; one leading event; at the cut the work is still going on. Measure with `python research/pass3/life.py s23` (rules in opening.md, section 5), then watch it once without the tool and say what the eye followed. The beauty of the painting stays: nothing pasted on, nothing softer than its surroundings.
1. The two men in turn as now; the flax woman, the thresher in the barn, the woman with the basket and the hogs work again (older code: `git show 9fb03b0:scenes/s23/scene.py`), small, never on the same pose as the men.
2. The birds as now (Solomon loves them); only the men stop and look up, the others work on.
3. From 6.0 the men work again; at the late white pigeon nobody flies up; the cut falls into the work.
4. The first frames of this scene are used again: s28 starts with exactly this picture, dead still. Keep the layers reusable (a function that draws the yard at a time t) and say in NOTES.md how s28 calls it.

longest length 8.5 s

## NOTICE (29 December, 16:40), after Solomon's third critique. This is not yet an order.
Because of Solomon's third critique (their own words: docs/SOLOMON.md, last section) the coordinator reads for this scene: nobody looks up or points at the birds any more; the men go on working. The birds stay. Orders above that ask for the reaction are void. Facts and ways: research/pass4/opening.md. **Before anybody builds here, the coordinator writes the new order below this notice, with a new last line for the longest length.**


## ORDER OF VERSION 4 (29 December, evening), after Solomon's third critique. It outranks everything above it, also the notice.

Solomon's words: docs/SOLOMON.md, last sections. Facts, code places and traps: research/pass4/opening.md. Rules for this pass: research/pass4/BRIEF.md.
**The two men never look up and never point.** They go on beating the straw, each in his own round, while the pigeons come down, the hard blow scares them up and the whole flock flies round the yard: the birds are the event and stay exactly as they are. The men must not stand still either (that was the fault of version 2). Mend the rhythm of the flax woman and the thresher as the report says. Do not change yard.py (s28 uses it) and delete no drawing.
longest length 7.25 s
