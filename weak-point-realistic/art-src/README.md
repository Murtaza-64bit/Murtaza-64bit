# Stage-one characters, drawn from scratch

Draft art, not installed in the game yet. No old sprite is used.

- `paint.py`: the painter. `FLAT=True` is the chosen style: four tones per material, no grain, no shine
- `small.py`: hero, bell crab, bell bat. `side.py`: owl, bell ringer. `boss.py`: the bell boss
- `show.py`: shrinks them to an 853x480 pixel grid with few colours and writes `preview.png` over `scene.png`

Run `python3 show.py` (needs numpy and opencv).

Style rules: medium pixel size, simple big shapes, dark outline, tinted by the scene light.
Edge light has a meaning: a thin cold edge on the hero always, a warm edge on an enemy only when it is about to strike.
The hero stays black. Next: animation frames, then installing in the game.
