export const meta = {
  name: 'margin-temp-sound',
  description: 'Simple temporary sound for finished scenes: one place, one feeling, the hits that matter; old cues moved to the new picture',
  phases: [{ title: 'Sound', detail: 'one agent for each group of scenes' }],
}
const OUT = {type:'object',required:['scenes','problems'],properties:{
  scenes:{type:'array',items:{type:'object',required:['id','cues','plays','checked','warnings'],properties:{id:{type:'string'},cues:{type:'number'},plays:{type:'string',description:'what is heard, second by second, short'},checked:{type:'string',description:'which hits were compared with the finished picture, and what was found'},warnings:{type:'string',description:'what audio/mix.py --only said'}}}},
  problems:{type:'string',description:'anything the director must know'}}}
// args: { "groups": [ { "ids": ["s09"], "note": "the feeling, the hits that matter, what rings over the cuts" } ] }   One scene a group; neighbours one after the other. Only when the final of the scene is accepted.
phase('Sound')
return await parallel(args.groups.map(g => () => agent(`You put simple temporary sound under finished scenes of "The Margin", an animated film without words made of medieval pictures. Work in Bash from: cd "/c/Users/Solomon/Documents/Projects/marginalis-animation". Python: .venv/Scripts/python.exe . Keep every command under 100 seconds. Do not touch git, install nothing, download nothing, no GPU, kill only processes you started. Nobody can answer questions: decide.
Your scenes: ${g.ids.join(', ')}. ${g.note || ''}
Read docs/SOUND.md first (the part about temporary sound is your order; then the ideas and motifs), then the top of audio/mix.py (the cue format), and for each scene: the top of scenes/<id>/NOTES.md (what happens when; the list of sounds with exact times for the present version), line 1 to 10 of scenes/<id>/DIRECTOR.md (its one feeling), audio/cues/<id>.json (the old table, made for the picture before). The length of each scene stands in edit/film.json.
For each scene in turn: write the new audio/cues/<id>.json (save the old one as out/versions/cues_before/<id>.json, make the folder if needed, do not overwrite a file that is already there), check at least six important hits against the finished picture out/scenes/<id>.mp4 with tools/frames.py, run audio/mix.py --only <id>, read the warnings and mend them. Look at the last cues of the scene before and the first cues of the scene after, so that nothing doubles and no hole of silence opens at the cut, except where silence is meant.
Simple and right is what is asked for, not rich: ten to twenty-five hits a scene, one ambience, one music bed. About 15 minutes a scene. Report exactly.`, {label:`sound ${g.ids.join('+')}`, phase:'Sound', schema: OUT})))