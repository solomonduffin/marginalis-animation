export const meta = {
  name: 'margin-round',
  description: 'Rebuild scenes after a critique: builder, then a viewer who knows nothing, then repair, twice',
  phases: [{ title: 'Build' }, { title: 'View' }, { title: 'Repair' }],
}
// args: { "pass": "c2", "critique": "two or three sentences: what Solomon said", "scenes": [ { "id": "s09", "note": "what matters most here, what must not be lost", "rounds": 2, "new": false } ] }   "new": true for a scene that does not exist yet (first add it to edit/film.json, "scenes")
// Before you start it: write the orders into scenes/sNN/DIRECTOR.md. Agents in a workflow cannot be sent messages; to steer one, add a section to its DIRECTOR.md (render.py tells the builder).
const PASS = args.pass || 'c2'
const CD = `Work in Bash from the project folder, where you start (it holds render.py; check with ls). Python: .venv/Scripts/python.exe . Keep every command under 100 seconds. Do not touch git, install nothing, kill only processes you started, put no names or project details into web requests. Nobody can answer questions: decide.`
const BUILT = { type: 'object', required: ['video', 'seconds', 'acting', 'happens', 'not_done', 'sounds', 'weakest'], properties: {
  video: { type: 'string' }, seconds: { type: 'number', description: 'measured length of the new final' }, acting: { type: 'string', description: 'last two lines of tools/acting.py, and why any remaining FAIL line is right' },
  happens: { type: 'string', description: 'second by second, what is truly on screen' }, not_done: { type: 'array', items: { type: 'string' } }, sounds: { type: 'string', description: 'new time of every event that is heard: "3.25 lands on the heap; 7.0 beam starts; ..."' }, weakest: { type: 'string' }, for_others: { type: 'string', description: 'anything a neighbouring scene or the director must know (changed first or last frame, new file)' } } }
const VIEW = { type: 'object', required: ['story', 'feelings', 'lost', 'too_fast', 'drags', 'faults', 'keep', 'brief_points', 'clear'], properties: {
  story: { type: 'string', description: 'what happens, in your own words, written BEFORE you read the brief' }, feelings: { type: 'string', description: 'what each main figure feels and wants, shot by shot, and how sure you are; written BEFORE you read the brief' },
  lost: { type: 'array', items: { type: 'string' }, description: 'moments you did not understand, with time' }, too_fast: { type: 'array', items: { type: 'string' }, description: 'things that were over before you had read them, with time' }, drags: { type: 'array', items: { type: 'string' }, description: 'what is too long, with time and the seconds to cut' }, faults: { type: 'array', items: { type: 'string' }, description: 'broken pictures: halos, floating or sliding feet, limbs apart, popping, a hand that does not hold what it holds, seams, soft beside sharp, empty or ugly frames; with time' },
  keep: { type: 'string' }, brief_points: { type: 'array', items: { type: 'string' }, description: 'points of the brief that a normal viewer would NOT see on screen, most important first' }, clear: { type: 'boolean', description: 'true only if story and feelings, written before the brief, were essentially what the brief wants, and nothing important is broken' } } }
const READ = s => `Read, in this order: scenes/${s}/DIRECTOR.md (your orders), docs/ACTING.md (the acting rules), docs/SOLOMON.md (Solomon's own words; the last critique is at the end), docs/SCENES.md (your scene and its neighbours), docs/KIT.md, docs/cast/FOOL.md, docs/BUILDER.md, docs/TEAR.md if the hole is in your scene, scenes/${s}/NOTES.md, then the code in scenes/${s}/.`
const build = (s, extra, isNew) => `You own scene ${s} of "The Margin", an animated film without words made of cut-outs from old public-domain art. Solomon, whose film it is, has given a new critique. In short: ${args.critique} ${isNew ? 'This scene is NEW: there is no older version. Follow the section about new scenes in docs/BUILDER.md; look at scenes/s21 to s24 as examples (each made from one large painting, taken apart into layers, with three or four quiet movements).' : ''} You make this scene so that it answers the critique and a stranger can say at every moment what the Fool feels and wants.
${CD}
${READ(s)}
Look at the present film first: tools/frames.py out/scenes/${s}.mp4 --every 0.5 (if it exists), and the first and last frames of your neighbours (order of the film: edit/film.json, not the numbers). Before you change anything copy it to out/versions/${s}_${PASS}_before/ (scenes/${s}/*.py, *.glsl, *.json and out/scenes/${s}.mp4).
${extra || ''}
Your order is the last section of DIRECTOR.md. The last "longest length" in that file is the limit: render.py refuses a longer final.
HOW:
1. Re-time first. Write the new beat list from the brief, set DUR, and move the existing events to their new times (a small function that turns new time into old time is often the quickest way for backgrounds, crowds and camera; the Fool himself gets new, held poses with kit/acting.py beats()).
2. Then act it: few poses, each one a clear drawing that would be understood as a still; held. Take out everything the brief does not ask for that competes with the beat.
3. Then new pictures where the brief needs them. Use art that is already in the project (assets/cut, the cast sheets docs/cast/*.jpg and docs/cast/*.md) before you cut new scans. Do not lose the beauty that is there: backgrounds, light, colour, texture stay as they are unless the brief says otherwise.
4. Look: --at for key frames at full size (is the face large enough? is the frame uncluttered? does the hand really hold the thing?), --strip over every action. python tools/acting.py ${s} must say PASS or you can say why not.
5. render.py ${s} --final. Check length, first and last frame against the brief. Export out/handover/${s}_first.png and ${s}_last.png. Bring scenes/${s}/NOTES.md up to date in place (no history, no second list): what happens when, sound events with times, how it is built, weak points. Leave audio/, edit/, kit/, docs/ and other scenes alone; if the kit has a bug, say so.
The queue lets one job use the GPU at a time; other builders are waiting too: judge with --at and --strip, render few finals. Aim to hand in within about 45 minutes. Be honest about what is weak: a stranger will watch it next.`
const view = s => `You have never seen this film. It has no words; its figures are paper puppets that deliberately move at only 8 poses a second. ${CD} You change nothing.
1. BEFORE you open anything else: make sheets of out/scenes/${s}.mp4 with tools/frames.py (see its first lines; write to out/frames/watch_${s}_${PASS}_*.jpg): the whole scene with --every 0.5, then --every 0.125 over every action and every close view of a face. Do not open docs/, scenes/ or history/ yet. Write down the story you see and what each figure feels and wants. A real viewer sees it once, at full speed: what is on screen for less than half a second, or is small, or happens beside something bigger, was not seen. Do not be generous: "I do not know" is the most useful answer there is.
2. List what lost you, what was too fast, and what is broken in the pictures (look at doubtful frames at full size with --at). Say also what is too long, with the seconds you would cut. Look at the last 6 s of the scene before and the first 4 s of the scene after (order: edit/film.json, not the numbers), only to judge the two cuts.
3. ONLY THEN read scenes/${s}/DIRECTOR.md and say which of its points are not visible to such a viewer. The brief does not excuse anything: if it had to be explained, it was not clear.`
const repair = (s, v, r) => `You take over scene ${s} of "The Margin" from its builder for round ${r} of repairs. ${CD}
${READ(s)}
A stranger has just watched out/scenes/${s}.mp4 without knowing the story. What they saw: ${v.story}
What they thought the figures feel and want: ${v.feelings}
Lost them: ${JSON.stringify(v.lost)}
Too fast: ${JSON.stringify(v.too_fast)}
Too long: ${JSON.stringify(v.drags)}
Broken pictures: ${JSON.stringify(v.faults)}
Points of the brief they could not see: ${JSON.stringify(v.brief_points)}
Worked, do not lose it: ${v.keep}
The order in DIRECTOR.md outranks this viewer. If its last section says ACCEPTED, repair only what is visibly broken.
First copy the present version to out/versions/${s}_${PASS}r${r}/ (scenes/${s}/*.py, *.glsl and out/scenes/${s}.mp4). Then repair, most important first: understanding before beauty, broken pictures before polish. The remedy for "not understood" is nearly always: larger, longer, alone in the frame, cause touching effect. Not: more. The scene must not get longer than its limit: pay for every held second with something that goes out. Check with --at, --strip and python tools/acting.py ${s}. Then render.py ${s} --final, look at it once more from first to last with tools/frames.py, export out/handover/${s}_first.png and _last.png, bring scenes/${s}/NOTES.md up to date (events and sound times). Leave audio/, edit/, kit/, docs/ and other scenes alone. Aim at 45 minutes.`
const LIST = args.scenes

const one = async S => {
  const log_ = []
  let b = await agent(build(S.id, S.note, S.new), { label: `build ${S.id}`, phase: 'Build', schema: BUILT })
  log_.push({ build: b })
  for (let r = 1; r <= (S.rounds || 2); r++) {
    const v = await agent(view(S.id), { label: `view ${S.id} (${r})`, phase: 'View', schema: VIEW })
    log_.push({ view: v }); if (!v) break
    log(`${S.id}, viewer ${r}: ${v.clear ? 'clear' : 'not clear yet: ' + (v.lost[0] || v.brief_points[0] || '').slice(0, 110)}`)
    if (v.clear && v.faults.length < 4) break   // a viewer always finds something
    const f = await agent(repair(S.id, v, r), { label: `repair ${S.id} (${r})`, phase: 'Repair', schema: BUILT })
    log_.push({ repair: f })
  }
  return { id: S.id, log: log_ }
}
const jobs = LIST.map(S => () => one(S))
return await parallel(jobs)