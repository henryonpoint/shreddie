# Shreddie

A 3D downhill snowboard and ski trick game that runs in the browser. Seven mountains, a practice park, eight riders, big air, rails, shortcuts and signature tricks.

**Play:** https://henryonpoint.github.io/shreddie/

## Mountains

Neon Nowhere, Japan, the Swiss Alps, the Himalayas, Aspen, the Moon and El Loco. Each has its own course, scenery, weather, music and best scores. The Moon also has its own gravity, plus star rings to fly through after every big drop. El Loco is the experts only one: a lava volcano in a wrestling mask with huge drops, snow ramps shaped by the mountain itself and geysers that launch you.

## Controls

| | Keyboard | Touch |
|---|---|---|
| Steer, spin, flip | Arrow keys | Stick |
| Jump | Hold Space, let go at the lip | Jump |
| Grab | J | Grab |
| Style | K | Style |
| Hit the closest rider | H or F | Hit |
| Boost | Shift | Boost |

Fill the meter for super mode. Land signature tricks in super mode to spell SHRED and keep it for the whole run.

## Race friends

Tap **Race friends**, create a room and share the link or 4 letter code. Up to 6 players, with computer riders in the empty spots. Players meet through public relays, then connect to each other directly where their networks allow it. `source/test/net.html` checks the connection.

## Audio

The song "Shreddie's Slopes" is by Henry. Voices were generated with the open Kokoro voice model.

## What is here

- `index.html`, `rider.js`: the game
- `r_*.json`: rider models. `props.json` and `*.webp`: world models and textures
- `source/`: scripts that generated the game files, kept for reference. They use the original workspace paths, so they need path changes to run elsewhere.

No build step is needed to play or host it. Serve the folder with any static host. three.js loads from jsDelivr.

Rider bodies are sculpted from the CC0 MakeHuman base mesh.
