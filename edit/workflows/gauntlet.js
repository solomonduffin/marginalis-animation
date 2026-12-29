export const meta = {
  name: 'margin-gauntlet',
  description: 'Build scenes and send each through the gauntlet: a stranger retells it, a blind critic compares it with its benchmark and with its older self, a repairer mends; at most four rounds',
  phases: [{ title: 'Build' }, { title: 'Judge', detail: 'stranger and blind critic, side by side' }, { title: 'Repair' }],
}
// args: { "pass": "v3", "critique": "what Solomon said, in two or three sentences",
//         "scenes": [ { "id": "s26", "note": "", "rounds": 2, "new": true, "chaos": true, "blender": false, "skipBuild": false, "after": "s23" } ] }
//   chaos: section 3 of research/pass3/chaos.md instead of the acting rules named there.  skipBuild: the scene is built, only judge and repair.  after: wait until this scene of the same run has its first build.
// Before you start it: the order stands as the last section of scenes/sNN/DIRECTOR.md, the benchmark in edit/bench.json, the scene in edit/film.json.
const PASS = args.pass || 'v3'
const CD = `Work in Bash from the project folder, where you start (it holds render.py; check with ls). Python: .venv/Scripts/python.exe . Keep every command under 100 seconds (longer ones in the background, then look again); a script that only checks something should finish in about a minute; put independent slow parts side by side in one call, but never more than one graphics job and one heavy processor job of yours at a time. Do not touch git, install nothing, kill only processes you started, delete nothing you did not make yourself (nothing in out/check, assets, out/versions, out/frames3d), put no names or project details into web requests. Nobody can answer questions: decide.
LOW RENDER SETTINGS are an order of Solomon: edit/quality.json says "draft" and stays so. render.py obeys by itself; Blender scripts take size and samples from cap() in kit/quality.py. Graphics jobs only through render.py, tools/blend.py or python -m kit.gpuq run.`
const BUILT = { type: 'object', required: ['video', 'seconds', 'checks', 'happens', 'not_done', 'sounds', 'weakest', 'blind_frames'], properties: {
  video: { type: 'string' }, seconds: { type: 'number', description: 'measured length of the new final' }, checks: { type: 'string', description: 'last lines of tools/acting.py, or of tools/chaos.py for a chaos scene, or of research/pass3/life.py for a picture of the year, and why any remaining FAIL is right' },
  happens: { type: 'string', description: 'second by second, what is truly on screen' }, not_done: { type: 'array', items: { type: 'string' } }, sounds: { type: 'string', description: 'time of every event that is heard: "3.25 lands on the heap; 7.0 beam starts; ..."' }, weakest: { type: 'string' },
  blind_frames: { type: 'array', items: { type: 'number' }, description: 'two times in seconds: the most important picture of the scene and the weakest one that is on screen for more than a second' },
  for_others: { type: 'string', description: 'anything a neighbouring scene or the director must know (changed first or last frame, new files, functions others can use)' } } }
const VIEW = { type: 'object', required: ['story', 'feelings', 'lost', 'too_fast', 'drags', 'faults', 'keep', 'brief_points', 'clear'], properties: {
  story: { type: 'string', description: 'what happens, in your own words, written BEFORE you read the brief' }, feelings: { type: 'string', description: 'what each main figure feels and wants, shot by shot, and how sure you are; or, where nobody acts, what the picture made you feel; written BEFORE you read the brief' },
  lost: { type: 'array', items: { type: 'string' }, description: 'moments you did not understand, with time' }, too_fast: { type: 'array', items: { type: 'string' } }, drags: { type: 'array', items: { type: 'string' }, description: 'too long or too calm, with time and the seconds to cut' }, faults: { type: 'array', items: { type: 'string' }, description: 'broken pictures: halos, floating or sliding feet, limbs apart, popping, a hand that does not hold what it holds, seams, soft beside sharp, empty or ugly frames; with time' },
  keep: { type: 'string' }, brief_points: { type: 'array', items: { type: 'string' }, description: 'points of the brief that a normal viewer would NOT see on screen, most important first' }, clear: { type: 'boolean', description: 'true only if story and feelings, written before the brief, were essentially what the brief wants, and nothing important is broken' } } }
const BLIND = { type: 'object', required: ['pairs', 'worst'], properties: {
  pairs: { type: 'array', items: { type: 'object', required: ['time', 'kind', 'picked', 'why'], properties: { time: { type: 'number' }, kind: { type: 'string', enum: ['benchmark', 'versus'] }, picked: { type: 'string', enum: ['frame', 'bench'], description: 'from tools/blind.py record: frame = the new picture won' }, why: { type: 'string' } } } },
  worst: { type: 'string', description: 'the one worst problem of the losing pictures, as a painter would name it, with the cure' } } }
const CHAOS = `THIS IS A CHAOS SCENE: section 3 of research/pass3/chaos.md replaces the acting rules it names; tools/chaos.py must pass, tools/acting.py need not. It must be WOAH: full, loud, frightening and funny, one current, one main event at a time. A repair must never make it calm again. Read also research/pass3/chaos_plan.md (its shots and hidden events), research/pass3/world_demons.md section 1, and the docstrings of kit/flow.py, kit/gags.py, kit/chaosfool.py, kit/paperdevil.py.`
const READ = S => `Read, in this order: scenes/${S.id}/DIRECTOR.md (its last section is your order, and names the plans you need in research/pass3/), docs/SOLOMON.md from "26 December 2026, 17:44" to the end, docs/BUILDER.md, docs/DIRECTION.md, docs/ACTING.md, docs/KIT.md, docs/cast/FOOL.md if he is in it, docs/TEAR.md if the hole is in it, scenes/${S.id}/NOTES.md and the code in scenes/${S.id}/ if they exist. ${S.chaos ? CHAOS : ''}${S.blender ? ' This is a 3D scene: read out/check/solid/README.md or the report the order names, and tools/blend.py, tools/blend_common.py. A pose of a paper or wooden figure lasts 3 frames, things from outside move on every frame. Measure one frame before you render the rest.' : ''}`
const END = S => `Then ONE final: render.py ${S.id} --final (a chaos or 3D scene may take longer: start it in the background). Look at it from first to last with tools/frames.py. Check length, first and last frame against the order and against the neighbours (order of the film: edit/film.json, not the numbers; out/handover/). Export out/handover/${S.id}_first.png and ${S.id}_last.png. Write scenes/${S.id}/NOTES.md, or bring it up to date in place: what happens when, first and last frame, sound events with times, how it is built, what was tried and thrown out, weak points. Leave audio/, edit/, kit/, docs/ and other scenes alone; if the kit has a bug, say so.`
const build = S => `You own scene ${S.id} of "The Margin", a wordless animated film made of cut-outs from old public-domain art. We build the next version after this critique of Solomon, whose film it is: ${args.critique}
You are a film-maker who wants to be proud of this scene, not a coder filling a ticket. ${S.new ? 'The scene is NEW: there is no older version (see "Making a new scene" in docs/BUILDER.md).' : 'The scene exists: change what the order says and lose nothing else.'}
${CD}
${READ(S)}
${S.note || ''}
Look first: the neighbours' last and first frames, the pictures and moving tests the order names, the benchmark picture (edit/bench.json, in research/raw/): your scene must stand beside it in drawing, colour, detail and composition, the style may differ. ${S.new ? '' : `Copy the present version to out/versions/${S.id}_${PASS}_before/ (scenes/${S.id}/*.py, *.glsl, *.json and out/scenes/${S.id}.mp4).`}
HOW: 1. the whole scene roughly, moving, from first to last second, in the first third of your time; look at it as a film. 2. The one picture that must stay in memory: make it beautiful as a still. 3. Then the rest, main event of each shot first. 4. Check: --at for key frames at full size (is there one place the eye lands first? soft beside sharp? halos? does the hand hold the thing?), --strip or tools/frames.py --every 0.125 over every action.
The longest length in DIRECTOR.md is the limit. Aim to hand in within about ${S.new ? 90 : 50} minutes. ${END(S)}
The queue lets one job use the graphics card at a time; others wait too: judge with small stills, render few finals. Be honest about what is weak: a stranger and a blind critic judge it next.`
const view = S => `You have never seen this film. It has no words; its figures are paper puppets that deliberately move at only 8 poses a second; now and then things that do not belong to that world move smoothly. ${CD} You change nothing.
1. BEFORE you open anything else: make sheets of out/scenes/${S.id}.mp4 with tools/frames.py (see its first lines; write to out/frames/watch_${S.id}_${PASS}_*.jpg): the whole scene with --every 0.5, then --every 0.125 over every action and every close view of a face. Do not open docs/, scenes/, research/ or history/ yet. Write down what happens and what each figure feels and wants. A real viewer sees it once, at full speed: what is on screen for less than half a second, or is small, or happens beside something bigger, was not seen. Do not be generous: "I do not know" is the most useful answer there is.
2. List what lost you, what was too fast, what is broken (look at doubtful frames at full size with --at), and also what is too long or too calm. Look at the last 4 s of the scene before and the first 4 s of the scene after, if they exist (order: edit/film.json, not the numbers), only to judge the two cuts.
3. ONLY THEN read scenes/${S.id}/DIRECTOR.md, its last order, and say which of its points are not visible to such a viewer. The brief does not excuse anything.${S.chaos ? ' This scene is MEANT to be overwhelming: too much at once is no fault here, as long as you can say what is going on, where the main figure is and what they try. Say instead where it is not wild enough, where figures only stand about, and where it turns to mud.' : ''}`
const blind = (S, times, r) => `You are a painter and printmaker who judges craft: drawing, colour, detail, composition. Not style, not period, not whether you like the subject. You know nothing about the film and nobody tells you anything. ${CD} You change nothing.
Make still pictures of the clip without looking at them: ${times.map(t => `.venv/Scripts/python.exe tools/frames.py out/scenes/${S.id}.mp4 --at ${t} -o out/frames/blind_${S.id}_r${r}_${t}.png`).join(' ; ')} (see the first lines of tools/frames.py if the call differs).
Then for each: .venv/Scripts/python.exe tools/blind.py make ${S.id} --frame THAT.png   (prints only a folder with A.jpg and B.jpg in random order).${r > 1 || !S.new ? ` Also one pair of kind "versus": the same moment in the version before. The older clip is the newest out/versions/${S.id}_${PASS}*/${S.id}.mp4; if the scene got another timing, take the moment that shows the same thing; if there is none, skip it: tools/blind.py make ${S.id} --frame NEW.png --bench OLD.png --kind versus` : ''}
Open only A.jpg and B.jpg of each folder with the Read tool. Choose the better-crafted one BEFORE you know which is which, give the reason in one sentence, and write it down with tools/blind.py record CODE A|B "reason" (it then tells which one you picked: "frame" is the film, "bench" the other picture). Never run reveal before record. Being beaten by a famous painting is normal; what we need is the exact reason.`
const repair = (S, v, b, r) => `You take over scene ${S.id} of "The Margin" from its builder for round ${r} of repairs. ${CD}
${READ(S)}
A stranger has just watched out/scenes/${S.id}.mp4 without knowing anything. ${v ? `What they saw: ${v.story}
What they thought the figures feel and want: ${v.feelings}
Lost them: ${JSON.stringify(v.lost)}
Too fast: ${JSON.stringify(v.too_fast)}
Too long or too calm: ${JSON.stringify(v.drags)}
Broken pictures: ${JSON.stringify(v.faults)}
Points of the order they could not see: ${JSON.stringify(v.brief_points)}
Worked, do not lose it: ${v.keep}` : '(no report: watch it yourself with fresh eyes)'}
A blind critic compared stills with a great picture, not knowing which was which: ${b ? JSON.stringify(b) : '(no report)'}
The order in DIRECTOR.md outranks both. If its last section says ACCEPTED, repair only what is visibly broken.
First copy the present version to out/versions/${S.id}_${PASS}r${r}/ (scenes/${S.id}/*.py, *.glsl and out/scenes/${S.id}.mp4). Then repair, most important first: understanding, then the broken pictures, then the critic's worst problem (drawing, light, composition), then polish. If a versus pair says the older picture was better, find out why and bring that quality back. ${S.chaos ? 'Never make the chaos calmer: make it clearer by light, size and direction.' : 'The remedy for "not understood" is nearly always: larger, longer, alone in the frame, cause touching effect. Not: more.'} The scene must not get longer than its limit. Aim at 45 minutes. ${END(S)}`
const built = {}
const one = async S => {
  const log_ = []
  if (S.after && built[S.after]) await built[S.after]
  let done; built[S.id] = built[S.id] || new Promise(r => { done = r })
  let b = S.skipBuild ? { blind_frames: S.times || [2, 5] } : await agent(build(S), { label: `build ${S.id}`, phase: 'Build', schema: BUILT })
  if (gates[S.id]) gates[S.id]()
  if (!S.skipBuild) log_.push({ build: b })
  const R = S.rounds === undefined ? 2 : S.rounds
  for (let r = 1; r <= R; r++) {
    const times = ((b && b.blind_frames) || [2, 5]).slice(0, 2)
    const [v, k] = await parallel([
      () => agent(view(S), { label: `stranger ${S.id} (${r})`, phase: 'Judge', schema: VIEW }),
      () => agent(blind(S, times, r), { label: `blind ${S.id} (${r})`, phase: 'Judge', schema: BLIND, effort: 'medium' })])
    log_.push({ view: v, blind: k })
    const won = k && k.pairs.filter(p => p.kind === 'benchmark').every(p => p.picked === 'frame')
    if (v) log(`${S.id}, round ${r}: ${v.clear ? 'clear' : 'not clear: ' + (v.lost[0] || v.brief_points[0] || '').slice(0, 110)}; blind: ${k ? k.pairs.map(p => p.kind[0] + ':' + p.picked).join(' ') : 'none'}`)
    if (v && v.clear && v.faults.length < 4 && won) break
    const f = await agent(repair(S, v, k, r), { label: `repair ${S.id} (${r})`, phase: 'Repair', schema: BUILT })
    log_.push({ repair: f }); if (f) b = f
  }
  return { id: S.id, log: log_ }
}
// gates: a scene with "after" waits for the first build of that scene
const gates = {}
for (const S of args.scenes) built[S.id] = new Promise(r => { gates[S.id] = r })
return await parallel(args.scenes.map(S => () => one(S).catch(e => { if (gates[S.id]) gates[S.id](); throw e })))
