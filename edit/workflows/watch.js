export const meta = {
  name: 'marginalia-watch',
  description: 'Fresh critics watch the whole film: one for story, one for pacing and joins, one for picture continuity',
  phases: [{ title: 'Watch' }],
}
const V = args.video
const CD = `Work in Bash from: cd "/c/Users/Solomon/Documents/Projects/marginalis-animation". Python: .venv/Scripts/python.exe . Commands under 90 seconds. Change nothing, do not touch git. The film is ${V}; tools/frames.py makes contact sheets from it: --t0 A --t1 B --every S -o out/watch/NAME.jpg (use --every 1 for a first pass in pieces of about 40 seconds, then 0.25 or 0.125 where something matters). Scene start times: .venv/Scripts/python.exe edit/film.py times .`
const FRESH = `You are seeing this film for the first time and know nothing about it. Do NOT open docs/, scenes/, history/, research/ or edit/ (apart from running film.py times). It has no words. Paper puppets move at 8 poses a second on purpose; some beings move smoothly on purpose. Some scenes may be rough: judge what they are trying to do, and say when you could not tell. ${args.note || ''}`
const S = { type: 'object', required: ['story', 'verdict', 'problems', 'strongest', 'weakest'], properties: {
  story: { type: 'string', description: 'the whole story as you understood it, in order, before any theory' }, verdict: { type: 'string', description: 'honest overall judgement in 5 sentences' },
  problems: { type: 'array', items: { type: 'object', required: ['time', 'scene', 'problem', 'fix', 'weight'], properties: { time: { type: 'string' }, scene: { type: 'string' }, problem: { type: 'string' }, fix: { type: 'string' }, weight: { type: 'string', enum: ['breaks the film', 'hurts', 'small'] } } } },
  strongest: { type: 'array', items: { type: 'string' } }, weakest: { type: 'array', items: { type: 'string' }, description: 'scene ids, worst first' }, cuts: { type: 'array', items: { type: 'string' }, description: 'only for the pacing critic: each join and whether it works; also what to shorten, lengthen or cut, in seconds' } } }
phase('Watch')
return await parallel([
  () => agent(`${FRESH} ${CD}\nYour job: STORY. Who is it about, what do they want, what changes, what does the ending mean? Is every step caused by the one before? Where did you get lost, where did you stop caring, what moved you, what surprised you? Is the ending earned? Is the humour landing?`, { label: 'story', phase: 'Watch', schema: S }),
  () => agent(`${FRESH} ${CD}\nYour job: PACING AND JOINS. Look at the last and first second of every neighbouring pair of scenes at --every 0.125: does one flow into the next (shape to shape, colour to colour, movement to movement)? Where is it rushed, where does it drag, which holds are too short to read, does intensity rise and rest in the right places? Fill in "cuts".`, { label: 'pacing', phase: 'Watch', schema: S }),
  () => agent(`${FRESH} ${CD}\nYour job: PICTURE. Does it look like one film made by one hand? Look for changes in colour, light, grain, edge treatment, scale and character design between scenes; for cheap-looking, empty, muddy, repeated or default-looking pictures; for figures with broken joints or halos. Grab single frames at full size (--at T -o file.png) from every scene and compare them with each other.`, { label: 'picture', phase: 'Watch', schema: S }),
])
