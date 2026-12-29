# Where is Willow?

A hidden-picture game about Willow, a grumpy girl with a huge striped bow, who plays hide-and-seek at a school where nobody is normal. A small sad story, ten busy pictures, eighty riddles, and a spooky jazz tune for every picture.

**[Play the game](https://phuelsdunk.github.io/where-is-willow/)**

![The menu with ten pictures](docs/img/menu.jpg)
![The kitchen](docs/img/game.jpg)

## Play it on your own computer

```
python3 -m http.server -d web
```

Then open http://localhost:8000. Every push to `main` puts the `web/` folder online with GitHub Pages.

## How it is made

There are no image files behind this: Python scripts draw every picture as vector lines, so it stays sharp at every zoom. The game itself is plain HTML, CSS and JavaScript without any framework.

| Folder | What is inside |
|---|---|
| `web/` | the finished game |
| `web/data/` | the riddle database, the story and the list of pictures |
| `studio/` | the workshop: a drawing library, one script per picture, the music |
| `docs/` | the [rulebook](docs/rulebook.md) and the [catalog](docs/catalog.md) of everything that can be drawn |
| `tests/` | a robot that plays the whole game |

## Change something

```
pip install -r requirements.txt
python3 studio/build.py            # shows all commands
python3 studio/build.py find pool  # riddles of one picture
python3 studio/build.py pool       # draw a picture again
python3 tests/play.py              # play everything (needs Chrome)
```
