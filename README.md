**This is not my original work.** [MKSERY](https://steamcommunity.com/profiles/76561198316859075)
made the platform in [Better Exosuit with Platform](https://steamcommunity.com/sharedfiles/filedetails/?id=2920285952),
and [Battle Engineer](https://steamcommunity.com/profiles/76561198145396989) cut it out as the standalone
[Exosuit Platform](https://steamcommunity.com/sharedfiles/filedetails/?id=2935499310) this fork starts
from. All original art and design are theirs; I only updated it for the current game. If either asks,
this comes down.

# Exosuit Platform - H&H Updated

A floor-standing stand that stores an exosuit, the way a diving suit locker stores a diving suit, and refills the suit's oxygen tank while it is powered. It changes no vanilla item, so it works with the vanilla exosuit or a modded one.

<!-- screenshot: docs/images/exosuit-platform.png (in-game, added later) -->

## Get it

[Exosuit Platform - H&H Updated on the Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3854510115).

To install from this repo instead, copy `ExosuitPlatform/` to `<Barotrauma>/LocalMods/ExosuitPlatform` and enable **Exosuit Platform - H&H Updated** in the Mods menu.

- Barotrauma 1.15.38.1, with or without the Home & Harbor DLC.
- Disable the old Workshop **Exosuit Platform** ([2935499310](https://steamcommunity.com/sharedfiles/filedetails/?id=2935499310)). Both define the same item, so only one may be enabled.

## What it does

A floor-standing platform that stores an exosuit and refills the suit's oxygen tank while it is powered.

| | Exosuit Platform | Vanilla Diving Suit Locker |
|---|---|---|
| Holds | 1 suit tagged `deepdivinglarge` (the exosuit and other suits of its size) | 1 diving suit, but not those |
| Oxygen refill | the tank inside the stored suit, while powered | the same |
| Power | 20 kW | 10 kW |
| Get it | fabricator, 20 s: 4 steel + 4 iron, mechanical 20 and electrical 20 | sub editor only |
| Move it | detach with a wrench; the stored suit drops out | fixed |
| Deconstruct | 4 steel + 4 iron | - |

### What this update changes

- **The oxygen refill works.** The old platform said it refilled the suit but had nothing that did.
  It now carries the vanilla locker's refill. It links itself to the submarine's oxygen generators or
  intake vent, so a platform built mid-campaign needs no sub editor.
- **The description is true.** The platform never recharged a battery or fuel rod, and still does
  not; the text no longer says so.
- **The wiring panel is the current vanilla one** (electric shock on a failed rewire, working spark
  effect).
- **It stands on the floor.** Hold Aim and press Use, and the platform drops to the deck under the cursor.
  On the wall grid its height left it stuck at one spot in a normal room. Its hazard-striped deck sits
  flush with the floor; the underside in the original art is not drawn.
- A misspelled attribute is fixed, and the suit slot shows the vanilla diving suit icon.

The identifier is unchanged, so platforms in an existing save carry over. See `CHANGELOG.md`.

## Testing status

- Published on the Workshop after a boot test. It has not been play-tested in game.
- A script, `tests/verify.py`, checks the package against the installed game after each update.
- Multiplayer has not been tested.

## Compatibility and known issues

- The refill needs power and a running oxygen generator or an intake vent on the same submarine.
- The platform finds the oxygen generators and intake vents once per round, the first time it is powered aboard. If
  that happened on another submarine or an outpost, the refill starts from the next round.
- It does not carry the `oxygentankrefiller` tag, so the Load Items order ignores it.
- A platform placed with 1.1.0 keeps that version's link setting in the save, which skips intake
  vents. On a sub with an intake vent and no oxygen generator, re-place it, or in the sub editor set
  its *Link With Other Vents Id Or Tag* to `oxygengenerator,intakevent`.
- English only. The original's Chinese text described the old behaviour and is not included.

## Credits

The platform, its art and its design are by [MKSERY](https://steamcommunity.com/profiles/76561198316859075)
(Workshop 2920285952), through the standalone cut by
[Battle Engineer](https://steamcommunity.com/profiles/76561198145396989) (Workshop 2935499310). The art
is used unchanged with credit and removed if the author asks. See `CREDITS.md`.

## For developers

The item identifier is `EXOdivingsuitlocker`. `tests/verify.py` fails when the platform's refill or wiring panel differs from the installed vanilla diving suit locker's; how to run it is in [docs/development.md](docs/development.md). Run it after a game update.

```
python -I tests/verify.py "<Barotrauma install dir>"
```

## License

MIT, see `LICENSE`. The license covers the code (`tests/`), not the platform art or the item design
(see `CREDITS.md`).

<sub>🤖 Generated with [Claude Code](https://claude.com/claude-code), built with [Orc-istration](https://github.com/Co0pDawg/Orc-istration) 🧌 in [Orca ADE](https://github.com/stablyai/orca) 🐋</sub>
