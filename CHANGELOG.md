# Changelog

## 1.1.1 (game 1.15.38.1)

- The refill now also links to intake vents. Subs that take oxygen from an intake vent and have no
  oxygen generator, such as the Knuckleduster, left the platform unlinked, so it never refilled.
- A platform placed with 1.1.0 keeps the old link setting in the save. Re-place it, or set its *Link
  With Other Vents Id Or Tag* to `oxygengenerator,intakevent` in the sub editor.

## 1.1.0 (game 1.15.38.1)

First release of the fork, from Exosuit Platform 1.0.1 (Workshop 2935499310, built for game 1.0.9.0).

- Added a working oxygen refill: the vanilla diving suit locker's `Vent`, which refills the tank
  inside the stored suit while the platform is powered. It links itself to the submarine's oxygen
  generators.
- Rewrote the description, which claimed a battery and oxygen refill the item never had.
- Replaced the wiring panel with the current vanilla locker's. The old one had two misspelled
  particle attributes the game ignored, an older failure sound and no electric shock.
- Fixed the misspelled `drawnventory` attribute on the suit slot, and added the vanilla suit slot icon.
- Made the platform linkable to oxygen generators and intake vents in the sub editor, as the vanilla
  locker is.
- Lowered the power draw from 50 kW to 20 kW, twice the vanilla locker's: the platform refills oxygen
  only and recharges nothing.
- The platform now mounts standing on the floor (`AttachesToFloor`) instead of on the wall grid, where
  its height pinned it between floor and ceiling. Platforms already mounted in a save stay put.
- The deck sits flush with the floor: the sprites stop just under the hazard stripe, so the underside
  in the art is not drawn. The art file is unchanged.
- Dropped the Chinese text, which described the old behaviour.
- Renamed the package to "Exosuit Platform - H&H Updated". The item identifier is unchanged.

Unchanged: the recipe, the wrench detach, the art and the suits it accepts.
