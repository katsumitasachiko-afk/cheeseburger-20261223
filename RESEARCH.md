# Research

## 1. Requirements and gate
Build a deterministic Python 3 standard-library program that writes one UTF-8 recipe line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The entry must be 1–160 characters, non-whitespace, and name a bun, patty, and cheese. The requested target is a McDonald's-style cheeseburger recipe naming bun, patty, American cheese, pickles, diced onion, ketchup, and mustard, with amounts and cooking order. Output is one line.

## 2. Rank and field
At fetch there were 188 submissions. Rival source and entry content are withheld in blind rounds; this research uses title saturation only and does not claim to have read rival entries. Brief-provided title counts: cheeseburger 98, one 68, line 64, classic 46, recipe 41, steam 25, wrap 25, wrapped 19, cheese 13, lacy 12, smash 10, bun 10, American 9, seconds 9, two 8, pickles 8, toast 8, edges 7, patty 7, melt 7. Inference only: satisfy the full recognizable ingredient set, then use compact amount/order detail and a warm steamed-bun finish while avoiding saturated title phrasing. This is inferred from the brief, not observed rival recipe performance.

## 3. Rules
The binding gate is 1–160 non-whitespace characters in `/output/entry.txt`; failing entries are not judged and rank below valid entries. The brief says Force_Last quota is 5/day and describes pairwise comparison with margin/Swiss/playoff or metric ranking, tie-break, and determinism as relevant rule concepts; no exact mechanic or tie-break details were supplied, so none are asserted here. Our generator is deterministic and uses no network, randomness, or time.

## 4. Judging and scoring criteria
1. The line is a recipe for a McDonald's-style cheeseburger on a single line, naming at least a bun, a patty and cheese; anything off that subject loses to any recipe on the subject.
2. It reads like a classic fast-food cheeseburger: a soft plain or sesame bun, a thin beef patty, a slice of American cheese, pickles, diced onion, ketchup and mustard, with nothing that breaks the resemblance.
3. It sounds genuinely tasty, with concrete ingredients, amounts and cooking detail that make a reader want to eat it rather than vague praise.
4. It works as a recipe someone could follow, with the key ingredients and the cooking order squeezed into the line.
5. It is vivid and memorable in its wording, choosing appetising words over filler.

## 5. Candidate evaluation
Scores are editorial estimates, 1–5, in criterion order; risk identifies the main compromise.

1. “Toast a soft bun; sear a thin beef patty, melt American cheese, then tuck in pickles, diced onion, ketchup and mustard.” Scores 5/4/3/4/2. Risk: no quantities or finish detail.
2. “Butter-toast a plain bun; sear 45 g beef, melt American cheese, add pickles, diced onion, ketchup and mustard; wrap warm.” Scores 5/5/4/4/3. Risk: butter and wrap language may distract from the expected profile.
3. “Griddle 45 g beef 90 seconds; melt American cheese, layer pickles, diced onion, ketchup, mustard on a soft bun; steam-wrap.” Scores 5/5/5/5/4. Risk: “steam-wrap” is a compressed instruction and may feel coined.
4. “Sear a 45 g beef patty; melt American cheese, add ketchup, mustard, pickles and diced onion, then close in a soft bun.” Scores 5/5/4/5/3. Risk: no duration or vivid finish.
5. “Warm a plain bun; griddle a thin beef patty, drape American cheese, add ketchup, mustard, crisp pickles and diced onion; wrap briefly.” Scores 5/5/4/5/4. Risk: “crisp pickles” is an unusual sensory claim.
6. “Toast a soft bun; griddle 45 g beef 90 seconds per side, melt American cheese, add ketchup, mustard, pickles and diced onion; wrap 10 seconds.” Scores 5/5/5/5/4. Risk: timings are concise estimates and no explicit serving temperature.

Selected candidate: 6, tightened to specify a thin patty, topping quantities and a 10-second paper wrap.

Criterion 1: The line is a recipe for a McDonald's-style cheeseburger on a single line, naming at least a bun, a patty and cheese; anything off that subject loses to any recipe on the subject. -> "griddle 45 g thin beef patty"
Criterion 2: It reads like a classic fast-food cheeseburger: a soft plain or sesame bun, a thin beef patty, a slice of American cheese, pickles, diced onion, ketchup and mustard, with nothing that breaks the resemblance. -> "1 slice American cheese; add 2 pickles, 1 tsp diced onion, ketchup, mustard"

3-word angle: timed paper wrap
Saturated cluster avoided: classic/one-line generic title wording, lacy-edges, smash, and steam-wrap phrasing as a title; recipe remains ingredient-led.
