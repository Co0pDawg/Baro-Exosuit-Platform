# Development notes

Moved from the README. The player-facing summary is in [README.md](../README.md).

## Verify

Requires Python 3.10+.

```
python -I tests/verify.py "<Barotrauma install dir>"
```

It fails when the platform's refill or wiring panel differs from the installed vanilla diving suit
locker's, when the vanilla exosuit loses the tag the platform accepts, or when the package's game
version is not the installed game's. It also checks the package's files, art and sprite paths. Run
it after a game update.
