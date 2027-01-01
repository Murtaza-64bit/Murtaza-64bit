# Stage-one characters, drawn from scratch

Draft art, not installed in the game yet. No old sprite is used.

- `paint.py`: the painter (shapes, materials, light)
- `boss.py`: the bell boss. `small.py`: the hero (idle, strike), the bell crab and the bell bat
- `px.py`: turns them into pixel art with a limited palette and writes `show.png` over `scene.png`
- `preview.png`: the last result (hero and boss)

Run `python3 px.py` here (needs numpy and opencv).

Style: dark pixel art like the game, clear pixels, few colours, no soft shine; the hero stays black.
Still to draw: the owl and the bell ringer; the crab and bat need the pixel style; then all animation frames.
