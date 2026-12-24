export const meta = {
  name: 'marginalia-heart',
  description: 'The points three fresh critics of the finished film named for the story: the wall child, the seam, the thumb, the wish before the fold, the siege',
  phases: [{ title: 'Touch' }],
}
const CD = `Work in Bash from: cd "/c/Users/Solomon/Documents/Projects/marginalis-animation". Python: .venv/Scripts/python.exe . Keep commands under 90 seconds. Do not touch git, do not install anything.`
const R = { type: 'object', required: ['done', 'not_done', 'final_rendered', 'check_time'], properties: { done: { type: 'string' }, not_done: { type: 'string' }, final_rendered: { type: 'boolean' }, check_time: { type: 'number', description: 'scene time of the frame that shows the change best' }, moved: { type: 'string', description: 'events whose time changed: old -> new, or none' } } }
phase('Touch')
return await parallel(args.jobs.map(j => () => agent(`You make the last change in scene ${j.id} of the film "The Margin", an animated film without words made of cut-outs from old public-domain art. The scene is finished and good; three fresh critics have just watched the finished film and said it can go out as it is. So the change must make it clearly better, or it is not made. ${CD}
Read scenes/${j.id}/NOTES.md (first and last parts), the last sections of scenes/${j.id}/DIRECTOR.md, docs/KIT.md where you need it, then the code you must change. Back up first: mkdir -p ${j.back}; copy scenes/${j.id}/*.py, *.glsl, NOTES.md and out/scenes/${j.id}.mp4 there.
THE CHANGE: ${j.what}
Nothing else changes: total length, first frame and last frame stay exactly as they are (compare them after the final). No readable letters or words. New art only from sources cleared in research/sources/*.jsonl with "use":"film" or already used in the film; shared rigs are read-only, your own parts go to assets/cut/${j.id}/.
Check with stills (render.py ${j.id} --at t1,t2,... --tag touch) at full size and one --strip. Then render.py ${j.id} --final; it must be in the render line by 10:32 (run date often; it is about 10:03 now; a final takes about one minute once its turn comes). If it is not clearly better by then, restore your backup and say so: that is a good result, too. Add a line to scenes/${j.id}/NOTES.md and, if an event moved, a MOVED: line at its end. Report honestly.`, { label: `touch:${j.id}`, phase: 'Touch', schema: R }).then(r => ({ id: j.id, ...r }))))
