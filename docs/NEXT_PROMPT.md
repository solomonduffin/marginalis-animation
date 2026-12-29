# The prompt for the next chat (version 4)
Written 29 December 2026 at Solomon's request. Solomon pastes the text below into a fresh chat.

---

Build version 4 of The Margin, my animated film. The project folder is C:\Users\Solomon\Documents\Projects\marginalis-animation. I watched version 3 and these are my notes, word for word:

"""
Okay some notes:

- I don't like the pig transition during 4:37 where it runs at the screen. It's too silly kid vibes. I do like the Yokai that run through before that though.
- The beginning drags just a tad. The scenes could each be shortened slightly. The intro of the fool could be a bit faster. It also is a bad intro. He trips on a snail and then is sad when people don't look at him? Can we rewrite this a bit?
-  Also in the beginning, I don't like the scenes here where the bird lands on the boat and they laugh, and where they point and look at the birds during the farming. I do like the man drinking water, and the birds flying around in the farm scene, just not the reaction.

 - Bring the portal out of view during the angel sequence.

- during the rose window sequence, there was an intermediate period during the pause where it was cooler. It was like a fractal where it almost was an optical illusion and it looked really cool. Unfinished, but cooler. Now it just speeds through them. I'd prefer it to be more like that cool fractalized optical illusion type thing.

- The geometer sequence is very cool, but I want it to be longer. That's one of my favorite parts is just the mathematical transformations. I liked aspects of it in v1 too. Combine them, build it up, do like 15 seconds of weird void mathematical transformations with no Fool in frame.

- and finally, speed up the end. It takes too long. Just find a natural way to move things along to wrap it up quicker.
"""

Only the notes between the quotation marks are my own words. The plan below was written by the agent before you and I agree with it; where it and my notes differ, my notes win.

**Before you change anything:** read docs/HANDOFF.md first. It is written for exactly this job: which scene each note means, what is settled, what is open, in which order to work. Then read docs/SOLOMON.md (everything I have said so far; my words outrank every other file) and, before you touch a scene, its report in research/pass4/. Then look at version 3 yourself (out/film/the_margin_v3.mp4) and at the rose window of the pause (out/film/v3_pause.mp4 from 8:10.96, or history/s40/0531_final.mp4). From HOW TO WORK in docs/PROMPT.md these hold: you are the director, one builder for a scene, one graphics job at a time, measure one Blender frame first, a fresh critic for every rebuilt scene, always a playable film. Its hours, the final quality and "nobody will answer" do not hold now.

**How to go about it**
1. Start right away with what my notes already settle: the pig out and the yokai kept, the bird on the boat and the pointing out, the opening scenes a little shorter, the portal out of the angel sequence.
2. At the same time make quick silent tests of the four things that are a matter of taste: the Fool's new introduction (two different ideas as small stills), the rose window in motion (the version of the pause beside your new ones), the order and tempo of the 15 seconds of mathematics, and a rough cut of the shorter end.
3. Then show me the tests with one short page: old and new length of each scene, and the few choices that are really mine. Wait for my answer once.
4. After my yes, build the rest without stopping: scenes, temporary sound, the whole film. Look at the whole film yourself before you call me, and tell me honestly what is still weak.

**Rules**
- Keep the low render settings until I say otherwise. Finishing is not a go ahead.
- Change only what my notes ask for. Everything else in the film stays as it is.
- Shorter means fewer beats and less waiting, not faster gestures. Clear is still more important than quick.
- Give the rose window and the mathematics the most care. Finish the illusion, do not only bring the old one back.
- You may use agents and the workflows in edit/workflows.
- Look at the pictures yourself. A report that says "done" is not proof.
- Commit and push often on the branch claude/project-thread-fvrvm8, keep history/ growing, open no pull request. Delete nothing that exists only on this laptop.
