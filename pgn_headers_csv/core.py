"""Turn the headers of a multi-game PGN file into a CSV and a quick results summary."""
import csv
import io
import re
import sys

COLUMNS = ["Date", "White", "Black", "Result", "WhiteElo", "BlackElo", "ECO", "Opening", "Event", "Site"]
HEADER = re.compile(r'^\[(\w+)\s+"((?:[^"\\]|\\.)*)"\]\s*$')


def read_games(text):
    """Return a list of header dicts, one per game, in file order."""
    games, current, in_moves = [], {}, False
    for line in text.splitlines():
        m = HEADER.match(line.strip())
        if m:
            if in_moves:  # a header after movetext starts a new game
                games.append(current)
                current, in_moves = {}, False
            current[m.group(1)] = m.group(2).replace('\\"', '"').replace("\\\\", "\\")
        elif line.strip():
            in_moves = True
    if current:
        games.append(current)
    return games


def to_csv(games, columns=COLUMNS):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for g in games:
        w.writerow({c: g.get(c, "") for c in columns})
    return out.getvalue()


def summary(games, player):
    """Record for `player` (case-insensitive name): wins, draws, losses, per colour."""
    rec = {"white": [0, 0, 0], "black": [0, 0, 0]}  # win, draw, loss
    for g in games:
        res = g.get("Result")
        for colour, key, win in (("white", "White", "1-0"), ("black", "Black", "0-1")):
            if g.get(key, "").lower() == player.lower():
                if res == win:
                    rec[colour][0] += 1
                elif res == "1/2-1/2":
                    rec[colour][1] += 1
                elif res in ("1-0", "0-1"):
                    rec[colour][2] += 1
    return rec


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print("usage: pgn-headers-csv FILE.pgn [--player NAME]")
        return 0
    text = open(argv[0], encoding="utf-8").read()
    games = read_games(text)
    if "--player" in argv:
        name = argv[argv.index("--player") + 1]
        rec = summary(games, name)
        for colour in ("white", "black"):
            w, d, l = rec[colour]
            n = w + d + l
            pct = f"{(w + d / 2) / n * 100:.0f}%" if n else "-"
            print(f"{name} as {colour}: +{w} ={d} -{l}  score {pct} ({n} games)")
    else:
        sys.stdout.write(to_csv(games))
    return 0
