export const meta = {
  name: 'marginalia-direction',
  description: 'Bring scenes to the new direction, check every point on screen with fresh eyes, then run the blind gauntlet',
  phases: [{ title: 'Direct' }, { title: 'Check' }, { title: 'Critic' }, { title: 'Fix' }, { title: 'Versus' }],
}
const ROOT = 'C:/Users/Solomon/Documents/Projects/marginalis-animation'
const CD = `Work in Bash from: cd "/c/Users/Solomon/Documents/Projects/marginalis-animation". Python: .venv/Scripts/python.exe . Keep commands under 90 seconds. Do not touch git, do not install anything, do not edit files unless told to.`
const CRITIC = { type: 'object', required: ['picked', 'why', 'story', 'unclear', 'understood', 'worst', 'others', 'best', 'motion_notes'], properties: {
  picked: { type: 'string', enum: ['frame', 'bench'], description: 'what blind.py record printed after your choice was locked in' }, why: { type: 'string' },
  story: { type: 'string', description: 'what happens, in your own words, written before anything was explained to you' }, understood: { type: 'boolean', description: 'true only if a stranger would follow every main event' }, unclear: { type: 'array', items: { type: 'string' } },
  worst: { type: 'string', description: 'the single worst problem, with time, place in frame, and what a master would do instead' }, others: { type: 'array', items: { type: 'string' } }, best: { type: 'string' }, motion_notes: { type: 'string' } } }
const critic = (s, t, video) => `You are a demanding critic of illustration and animation, shown work by people you do not know. You owe nobody kindness and nobody cruelty. ${CD}
Do these steps strictly in order. Do NOT open docs/, scenes/, research/, history/ or any notes: you must judge only what is on screen.
1. Grab the still: .venv/Scripts/python.exe tools/frames.py ${video} --at ${t} -o out/blind/${s}_still.png   (do not look at this file)
2. .venv/Scripts/python.exe tools/blind.py make ${s} --frame out/blind/${s}_still.png   It prints a folder holding A.jpg and B.jpg in random order. Look at both, full size, then at details (crop with PIL into your scratch folder if needed).
3. Which of the two is the better crafted picture? Judge drawing, colour, detail and composition. NOT style, subject, age or medium: a modern-looking picture is not worse, an old one is not better. Decide, then lock it in: .venv/Scripts/python.exe tools/blind.py record FOLDERNAME A "one-sentence reason"   (or B). Only then does it tell you which was which. Never run "reveal".
4. Now the motion. It is a film with no words, and characters are paper puppets that deliberately move at 8 poses a second. Make sheets with tools/frames.py from ${video}: the whole scene at --every 0.5, then --every 0.125 over each important action. Read them like a flick book. Write down what happens, in order, in plain words, and what each character wants and feels. Mark anything you had to guess.
5. Look hard for faults: cut-outs with halos or bites, figures floating or sliding, limbs coming apart, seams, soft beside sharp, muddled staging, dead stretches, popping, repeated stamps, cheap-looking light, default-3D look, empty corners. Also: any readable letter or word anywhere (there must be none, in any language), and anything that could hurt or mock a living religion.
Report. "worst" must be the one change that would raise the scene most.`
const FIXR = { type: 'object', required: ['changed', 'before', 'after', 'new_video', 'backup', 'hero_time'], properties: { changed: { type: 'string' }, before: { type: 'string' }, after: { type: 'string' }, new_video: { type: 'string' }, backup: { type: 'string', description: 'folder with the old scene files and old video' }, hero_time: { type: 'number' }, notes: { type: 'string' } } }
const fix = (s, t, c, r, beat) => `You are the builder of ${s} of the film "The Margin". ${CD.replace(', do not edit files unless told to', '')} Read docs/BUILDER.md, docs/DIRECTION.md, docs/KIT.md, your scene in docs/SCRIPT.md, scenes/${s}/NOTES.md and scenes/${s}/scene.py. The scene exists; a blind critic has just judged it (round ${r}).
Critic's choice against the benchmark: ${c.picked === 'frame' ? 'our frame won' : 'the benchmark won'}. Reason: ${c.why}
What the critic thought was happening: ${c.story}
Unclear to the critic: ${JSON.stringify(c.unclear)}
WORST PROBLEM: ${c.worst}
Also noted: ${JSON.stringify(c.others)}
Motion: ${c.motion_notes}
Best thing, do not lose it: ${c.best}
${beat ? 'Director: ' + beat : ''}
If scenes/${s}/DIRECTOR.md exists, its points come before everything else unless already done. Read "Lessons from the gauntlet" in docs/BUILDER.md: they are the faults blind critics name most.
YOUR JOB: first copy the current version: mkdir -p out/versions/${s}_r${r}; copy scenes/${s}/*.py, *.glsl and other source files there, and the current video, renamed exactly ${s}.mp4. Then fix the worst problem properly, then the others in order of how much they raise the scene, without breaking what works or the IN and OUT contracts. Look at your frames before and after, full size. Render the new version (--final if it takes under about 5 minutes of queue time; otherwise the strongest preview you can), and check it with --strip. If you use only a preview, say so. Finish within about 25 minutes. Give the time of the best still for the next blind test.`
const VS = { type: 'object', required: ['picked', 'why', 'motion_better'], properties: { picked: { type: 'string', enum: ['new', 'old', 'tie'] }, why: { type: 'string' }, motion_better: { type: 'string', enum: ['new', 'old', 'same'] }, still_wrong: { type: 'array', items: { type: 'string' } } } }
const versus = (s, f, oldv, t) => `You compare two versions of one animated shot without knowing which is newer. ${CD} Do not open docs/, scenes/, research/ or history/.
1. .venv/Scripts/python.exe tools/frames.py ${f.new_video} --at ${f.hero_time} -o out/blind/${s}_n.png ; .venv/Scripts/python.exe tools/frames.py ${oldv} --at ${t} -o out/blind/${s}_o.png
2. .venv/Scripts/python.exe tools/blind.py make ${s} --frame out/blind/${s}_n.png --bench out/blind/${s}_o.png --kind versus    then look at A.jpg and B.jpg in the folder it prints and choose the better crafted picture (drawing, colour, detail, composition, clarity). Lock it in with: .venv/Scripts/python.exe tools/blind.py record FOLDER A "reason"  (or B). It then prints frame (= new) or bench (= old).
3. Then compare the motion of the two videos with tools/frames.py sheets (--every 0.5, and 0.125 on the main actions): which tells its story more clearly and moves better?
Report honestly; if they are equal say tie.`
const DIRR = { type: 'object', required: ['done', 'not_done', 'new_video', 'hero_time', 'dur'], properties: { done: { type: 'array', items: { type: 'string' } }, not_done: { type: 'array', items: { type: 'string' }, description: 'points you did not do, and why' }, new_video: { type: 'string' }, hero_time: { type: 'number' }, dur: { type: 'number', description: 'measured length of the new video in seconds' }, notes: { type: 'string' } } }
const direct = (s, note, missing) => `You own scene ${s} of the film "The Margin", an animated film without words made of cut-outs from old public-domain art. ${CD.replace(', do not edit files unless told to', '')}
Read, in this order: scenes/${s}/DIRECTOR.md (all points that are not yet on screen are your job; the newest section holds where they differ), docs/DIRECTION.md (above all THE SPINE at the end), docs/BUILDER.md, docs/KIT.md, docs/cast/FOOL.md, scenes/${s}/NOTES.md, your scene and its two neighbours in docs/SCRIPT.md, then the code in scenes/${s}/. Look at the current video out/scenes/${s}.mp4 with tools/frames.py before you change anything, and at the last and first frames of your neighbours.
${note ? 'Director: ' + note : ''}
${missing ? 'A fresh pair of eyes checked your last version and these points are NOT visible on screen yet. Do exactly these:\n' + missing : 'First back up: mkdir -p out/versions/' + s + '_dir2; copy scenes/' + s + '/*.py, *.glsl and the current video there. Then do every point, the ones marked MUST first. They are changes of STORY: act them, do not just place them. A feeling needs a clear pose, a face, and time to read it (at least 6 poses of 1/8 s).'}
Keep everything that already works. New art comes only from sources cleared in research/sources/*.jsonl with "use":"film" or already used in the film. The shared rigs in assets/cut/fool and assets/cut/cast are read-only for you; put your own parts under assets/cut/${s}/.
Judge with stills (--at) and strips (--strip), full size, honestly. The GPU line is long: prepare several times in one command, edit while you wait (the renderer reads your code when its turn comes). Then render --final, check length and first and last frame against the neighbours, update scenes/${s}/NOTES.md (sound cue times!) and export out/handover files your neighbours use. Finish within about 40 minutes. Report honestly what you did not do.`
const CHK = { type: 'object', required: ['points', 'all_musts_visible', 'story'], properties: { story: { type: 'string', description: 'what you saw, written before reading the notes' }, all_musts_visible: { type: 'boolean' }, points: { type: 'array', items: { type: 'object', required: ['point', 'visible', 'where'], properties: { point: { type: 'string' }, visible: { type: 'boolean' }, where: { type: 'string', description: 'time and what you see; if not visible, what is missing' } } } } } }
const check = (s, video) => `You are a script supervisor with fresh eyes. ${CD}
1. Make sheets of ${video} with tools/frames.py (--every 0.5 for all of it, then 0.125 around every event) and write down the story you see BEFORE reading anything else.
2. Then read all sections of scenes/${s}/DIRECTOR.md. For each point say whether a normal viewer, seeing it once at full speed, would SEE it: big enough, long enough, clear enough. Do not read code or the builder's notes, do not be generous: a thing that must be pointed out is not visible.`
const LIMIT = args.rounds || 4
const out = await parallel(args.scenes.map(S => async () => {
  let video = S.video || `out/scenes/${S.id}.mp4`, t = S.t, log_ = []
  if (S.direct !== false) {
    let d = await agent(direct(S.id, S.note), { label: `direct:${S.id}`, phase: 'Direct', schema: DIRR })
    if (d) {
      const k = await agent(check(S.id, d.new_video), { label: `check:${S.id}`, phase: 'Check', schema: CHK })
      log(`${S.id}: directed${k ? (k.all_musts_visible ? ', every MUST visible' : ', some MUST not visible yet') : ''}`)
      let d2 = null
      if (k && !k.all_musts_visible) { d2 = await agent(direct(S.id, S.note, k.points.filter(p => !p.visible).map(p => '- ' + p.point + ' | ' + p.where).join('\n')), { label: `direct2:${S.id}`, phase: 'Direct', schema: DIRR }); d = d2 || d }
      log_.push({ round: 0, direct: d, check: k }); video = d.new_video.replace(/\\/g, '/').replace(ROOT + '/', ''); t = d.hero_time
    }
  }
  for (let r = 1; r <= (S.rounds || LIMIT); r++) {
    const c = await agent(critic(S.id, t, video), { label: `critic:${S.id} r${r}`, phase: 'Critic', schema: CRITIC })
    if (!c) { log_.push({ round: r, failed: true }); break }
    const won = c.picked === 'frame' && c.understood
    log_.push({ round: r, critic: c, won }); log(`${S.id} round ${r}: ${c.picked === 'frame' ? 'beats' : 'loses to'} benchmark, story ${c.understood ? 'clear' : 'NOT clear'}`)
    if (won && !(S.min && r < S.min)) break
    if (r === (S.rounds || LIMIT)) break
    const f = await agent(fix(S.id, t, c, r, S.note), { label: `fix:${S.id} r${r}`, phase: 'Fix', schema: FIXR })
    if (!f) { log_[log_.length - 1].fix = 'failed'; break }
    const oldv = `${f.backup.replace(/\\/g, '/').replace(/\/$/, '')}/${S.id}.mp4`
    const v = await agent(versus(S.id, f, oldv, t), { label: `versus:${S.id} r${r}`, phase: 'Versus', schema: VS })
    log_[log_.length - 1].fix = f; log_[log_.length - 1].versus = v
    if (v && v.picked === 'old' && v.motion_better !== 'new') {
      await agent(`${CD.replace(', do not edit files unless told to', '')} Restore the previous version of ${S.id}: copy the source files from ${f.backup} back to scenes/${S.id}/ and its video back to out/scenes/${S.id}.mp4 (or out/preview if it was a preview). First save the rejected version in out/versions/${S.id}_rejected_r${r}/. Verify the files match. Report one line.`, { label: `restore:${S.id}`, phase: 'Versus' })
      log(`${S.id} round ${r}: old version kept`)
    } else { video = f.new_video.replace(/\\/g, '/').replace(ROOT + '/', ''); t = f.hero_time }
  }
  return { id: S.id, video, t, log: log_ }
}))
return out
