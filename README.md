# pgn-headers-csv

Turn the header tags of a multi-game PGN file (the `[White "..."]` lines) into a CSV, or get a quick win/draw/loss record for one player split by colour. Python standard library only.

Use it to open a month of your games in a spreadsheet, sort by opening or opponent rating, and see where the points go.

I built ChessMoveCalc, a free set of browser chess tools. After you have found a game worth a closer look in the spreadsheet, [analyse a finished game](https://chessmovecalc.com/blog/how-to-analyze-chess-games/) position by position; this script itself is independent of the site and works offline.

## Usage

CSV of every game:

```bash
python3 -m pgn_headers_csv examples/club-games.pgn
```

```text
Date,White,Black,Result,WhiteElo,BlackElo,ECO,Opening,Event,Site
2026.11.03,alice,bob,1-0,1612,1580,C50,Italian Game,Club night,Online
2026.11.10,bob,alice,1/2-1/2,1578,1618,B20,Sicilian Defense,Club night,Online
2026.11.17,alice,carol,0-1,1615,1702,D02,Queen's Pawn Game,Club night,Online
```

Record for one player (name match is case-insensitive):

```bash
python3 -m pgn_headers_csv examples/club-games.pgn --player alice
```

```text
alice as white: +1 =0 -1  score 50% (2 games)
alice as black: +0 =1 -0  score 50% (1 games)
```

`+W =D -L` means wins, draws, losses. Score is `(W + D/2) / games`.

As a library:

```python
from pgn_headers_csv import read_games, to_csv

games = read_games(open("my_games.pgn", encoding="utf-8").read())
open("games.csv", "w").write(to_csv(games))
```

Columns can be changed by passing `columns=[...]` to `to_csv` (any PGN tag name works). Missing tags become empty cells and values containing commas are quoted.

## Limitations

- Reads headers only; it does not replay the moves.
- Games without any header tags are ignored, and games where the result tag is `*` are not counted in the record.

## Tests

```bash
python3 -m unittest discover -s tests -t .
```

(Run from the repository root; one test reads `examples/club-games.pgn`.)

## License

MIT, see [LICENSE](LICENSE).
