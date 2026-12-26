export const meta = {
  name: 'margin-view-film',
  description: 'Three independent viewers watch a complete draft of the film: a stranger, an editor for rhythm, an auditor for the critique',
  phases: [{ title: 'Watch', detail: 'stranger, editor, auditor' }],
}
// args: { "film": "out/film/draft.mp4", "tag": "c2", "points": "1 ...\n2 ..." (every point of the critique, in Solomon's words, numbered), "praised": "what Solomon praised (docs/HANDOFF.md, What must not get lost)", "editor": "one sentence on what to watch for, for example: the version before was called too fast", "gap": "anything a viewer must know, for example a scene that is still missing" }
const V = args.film
const TAG = args.tag || 'a'
const GAP = args.gap || ''
const how = `Project folder: C:/Users/Solomon/Documents/Projects/marginalis-animation (Git Bash; python is .venv/Scripts/python.exe). The film: ${V} (24 fps, no sound to judge; the film has no words on purpose). ${GAP}
How to watch: make sheets of frames and look at them with the Read tool, in order from the start to the end:
  .venv/Scripts/python.exe tools/frames.py ${V} --t0 0 --t1 30 --every 0.5 --cols 8 --w 236 -o out/frames/view_${TAG}_NAME_01.jpg
Take about 30 seconds of film a sheet (60 frames), so about 20 sheets for the whole film. Where a face or an action decides what you understand, look closer: --every 0.125 over one or two seconds with --cols 4 --w 480, or single frames at --w 960. The motion is on purpose 8 poses a second. Use a file name of your own instead of NAME. Do not start any render, do not change any file of the project, do not use the GPU.
Judge what is on the screen, not what may be meant. Give times in film seconds (mm:ss). Be concrete and honest; do not be kind. Never use a pronoun for the people who made the film other than they.`
const S = {type:'object',properties:{
 story:{type:'string',description:'the whole story as you understood it, scene by scene in plain words, 250 to 450 words'},
 who:{type:'string',description:'who the main figure is, what they want, and how their feeling changes over the film, with times'},
 lost:{type:'array',items:{type:'object',properties:{at:{type:'string'},what:{type:'string'},weight:{type:'string',enum:['breaks the story','weakens it','small']}},required:['at','what','weight']}},
 drags:{type:'array',items:{type:'object',properties:{at:{type:'string'},what:{type:'string'},cut_seconds:{type:'number'}},required:['at','what','cut_seconds']}},
 too_fast:{type:'array',items:{type:'object',properties:{at:{type:'string'},what:{type:'string'}},required:['at','what']}},
 best:{type:'array',items:{type:'string'},description:'the moments that must not be touched, with times'},
 ugly:{type:'array',items:{type:'string'},description:'visible faults: broken limbs, things floating, wrong scale, jumps, with times'},
 answers:{type:'array',items:{type:'object',properties:{q:{type:'string'},a:{type:'string'}},required:['q','a']}},
 three_changes:{type:'array',items:{type:'string'},description:'the three changes that would help the whole film most, in order'}},
 required:['story','who','lost','drags','too_fast','best','ugly','answers','three_changes']}
phase('Watch')
const jobs = [
 {k:'stranger',p:`You are an ordinary, attentive viewer. You know nothing about this film. Do NOT open any document, script, note, scene code or git history of the project: only the film. Watch it once in order and write the story down as you go; only then look closer at places where you were lost.
${how}
Answer these questions in "answers", from the pictures alone, only after you have written the story: 1 Why does the main figure take the golden tool, and what does it do to them? 2 What happens to their eyes, and what does it mean? 3 What is the hole, who made it, and when do you see it again? 4 Several times a hand is held out to the main figure. When, by whom, what does the figure do each time, and how does it end? 5 What becomes of the creatures? 6 Is anything healed at the end, and how do you know? 7 What is the small stick with a face, and what does it feel? 8 Where did you want to look away or skip, where did you want more? 9 What does the film say, in one sentence?`},
 {k:'editor',p:`You are an experienced film editor who is asked for a rhythm report. Do NOT open the project's documents or notes: only the film. ${args.editor || ''} For every scene say (in "answers", q = the scene's time span, a = your judgement): its job in one line, whether its length is right, the one moment it exists for and whether that moment gets the best place and enough time, and what you would cut or hold, in seconds. Look at the curve of the whole: where are the peaks, where the rests, do two scenes in a row do the same thing, does the second half tire? Put real cuts with seconds into "drags".
${how}`},
 {k:'auditor',p:`You check whether a new version of a film answers the critique it was made for. The critique (of the version before), in the critic's own order and words:
${args.points}
Praised in the version before, must still be there: ${args.praised || '(nothing given)'}. Say so if any of it got weaker.
For each of these points give in "answers" (q = the point, a = "SOLVED", "PARTLY" or "NOT SOLVED", then the proof with times, then what is still missing). Be the critic: they will watch it once, at normal speed.
${how}`}]
const run = jobs.filter(j => j.k !== 'auditor' || args.points)
const r = await parallel(run.map(j => () => agent(j.p, {label:`watch:${j.k}`, phase:'Watch', schema:S})))
return run.map((j,i) => ({viewer:j.k, report:r[i]}))