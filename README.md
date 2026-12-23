# Cheeseburger recipe

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) [![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/katsumitasachiko-afk/cheeseburger-20261223/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) [![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/katsumitasachiko-afk/cheeseburger-20261223/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

## Entry and strategy

Soft bun; griddle 45 g thin beef patty 90 sec/side; melt 1 slice American cheese; add 2 pickles, 1 tsp diced onion, ketchup, mustard; paper-wrap 10 sec.

The deterministic Python 3 program writes one compact, followable fast-food cheeseburger recipe to `entry.txt`. It uses a thin measured beef patty, American cheese and the full classic condiment set, with griddle timing and a short steam-wrap finish.

Run with `python3 main.py`. Set `MAKEFUN_OUTPUT_DIR` to choose the output directory; it defaults to `/output`.

Verification: 153 characters including the trailing LF; one UTF-8 line; 152 visible characters; within the 1–160-character gate.

Criterion 1: The line is a recipe for a McDonald's-style cheeseburger on a single line, naming at least a bun, a patty and cheese; anything off that subject loses to any recipe on the subject. -> "griddle 45 g thin beef patty"

Criterion 2: It reads like a classic fast-food cheeseburger: a soft plain or sesame bun, a thin beef patty, a slice of American cheese, pickles, diced onion, ketchup and mustard, with nothing that breaks the resemblance. -> "1 slice American cheese; add 2 pickles, 1 tsp diced onion, ketchup, mustard"
