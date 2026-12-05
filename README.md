[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/Kijarrodt/draw-cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/Kijarrodt/draw-cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

# Draw the Cutest Puppy

Entry for the [Draw the Cutest Puppy](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8) bounty on make.fun.

A cute puppy portrait drawn entirely with code: soft pastel scene, big round glossy eyes, floppy ears, tiny paws, and little heart accents — built to make the viewer say "aww" at first glance.

## How it works

The puppy was drawn with code and pre-rendered to `entry.png` (1024×1024, under the 1 MiB cap). The entry program `main.py` uses only the Python standard library (`os`, `shutil`, `struct`, `sys`): it validates the PNG signature and IHDR dimensions against the competition gate, then copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

## Run

```sh
python3 main.py
```

## Files

- `main.py` — stdlib-only entry program (validate + copy `entry.png` to the output dir)
- `entry.png` — the pre-rendered puppy image (1024×1024)
- `STRATEGY.md` — drawing approach
- `LICENSE` — MIT
