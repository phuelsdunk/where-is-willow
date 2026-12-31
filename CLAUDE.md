# Where is Willow?

Hidden-picture game (Wimmelbild). Python draws the pictures as SVG, a small static web app plays them.
Status: **feature freeze**. Fix bugs and polish, no new features unless the owner asks. Talk in simple English.

## Save tokens: read little, look at pictures late
1. Never print whole files from `studio/` or any SVG. Lines are long: use `grep -n word file | cut -c1-200`.
2. Which function draws what: look once at `docs/img/things.png` / `docs/img/kids.png`, or grep `docs/catalog.md`. Never redraw something that exists.
3. A riddle's text or place: `python3 studio/build.py find pool`, then edit that one line in `web/data/riddles.json`.
4. Change a level, then `python3 studio/build.py pool` and `python3 studio/build.py look pool 560 880 300` (middle x, middle y, width). Look at the small crop, not the whole picture. Several spots fit in one call.
5. New art that could be used twice goes into `studio/willow/`, not into the level.

## Where things are
| Path | What |
|---|---|
| `web/` | the finished game, deployed as it is: `index.html`, `style.css`, `game.js` |
| `web/data/riddles.json` | **riddle database**, one riddle per line, 8 per picture, the first is always Willow |
| `web/data/pictures.json` | story texts and the list of pictures (order = menu order, sorted by `build.py hidden`) |
| `web/levels` `web/story` `web/music` `web/img` | generated, never edit by hand |
| `studio/build.py` | the only command you need (run it without arguments for help) |
| `studio/willow/` | library: `draw` lines, light, pencil · `things` props, animals · `people` kids, clothes, poses · `world` rooms, islands, furniture, Stage · `scenery` big one-off pieces |
| `studio/levels/` | one short script per picture, plus `story.py` |
| `studio/music.py` | one tune per picture. Also writes `web/data/loops.json` (loop lengths, generated): never cut or re-encode an mp3 by hand |
| `docs/rulebook.md` | the design rules. **Read it before drawing anything new** |
| `docs/catalog.md` | how to use the functions, and all signatures |

## Riddle fields
`picture, name, tag, x, y, rx, ry, pin, ask, hint, won, end`. Scene units are 1400 x 1330.
`tag` is the `tag('name', …)` in the level script: build.py reads its place and fills x, y, rx, ry. `pin:true` means the place was set by hand and build.py leaves it alone (use it when only a part is visible). Keep the order inside a picture: saved stars go by position.

## New level
`build.py new attic "The attic"` → fill `studio/levels/attic.py` → `build.py attic` → write 8 riddles → `build.py thumb attic x y w` (crop without Willow) → tune in `music.py` → `build.py check` → `python3 tests/play.py attic`.

**Always give the owner the new picture as its own artifact**, so it can be played alone: `build.py solo attic` → publish `out/solo/attic/` as one artifact per picture.

## Order and locks
Pictures open one after the other: all 8 riddles solved (hint or shown solution counts) opens the next. The order is easy to hard = how much of Willow can be seen (`shows` in `pictures.json`). After every change to Willow's place run `build.py hidden attic`: it measures and sorts. `check` complains if the order is wrong. New pictures: about 8 to 12 % visible, and `pin` her tap area to the visible part (`hidden` prints it).

## Before a commit
`python3 studio/build.py check && python3 tests/play.py`. Drawing is deterministic: if you refactor, `build.py all` must leave `git status` clean in `web/`. Pushing to `main` deploys the game.
