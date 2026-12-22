# Shreddie

A 3D downhill snowboard and ski trick game that runs in the browser. Four mountains, seven riders, big air, rails, shortcuts and signature tricks.

**Play:** https://henryonpoint.github.io/shreddie/

## Mountains

Neon Nowhere, Japan, the Swiss Alps and the Himalayas. Each has its own course, scenery, weather, music and best scores.

## Controls

| | Keyboard | Touch |
|---|---|---|
| Steer, spin, flip | Arrow keys | Stick |
| Jump | Hold Space, let go at the lip | Jump |
| Grab | J | Grab |
| Style | K | Style |

Land signature tricks to spell SHRED for endless boost.

## What is here

- `index.html`, `rider.js`: the game
- `r_*.json`: rider models. `props.json` and `*.webp`: world models and textures
- `source/`: scripts that generated the game files, kept for reference. They use the original workspace paths, so they need path changes to run elsewhere.

No build step is needed to play or host it. Serve the folder with any static host. three.js loads from jsDelivr.

Rider bodies are sculpted from the CC0 MakeHuman base mesh.
