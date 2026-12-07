import unittest
from pgn_headers_csv import read_games, to_csv, summary

PGN = open("examples/club-games.pgn", encoding="utf-8").read()


class T(unittest.TestCase):
    def test_reads_three_games(self):
        g = read_games(PGN)
        self.assertEqual(len(g), 3)
        self.assertEqual(g[1]["White"], "bob")
        self.assertEqual(g[2]["Opening"], "Queen's Pawn Game")

    def test_csv_header_and_rows(self):
        lines = to_csv(read_games(PGN)).splitlines()
        self.assertEqual(lines[0], "Date,White,Black,Result,WhiteElo,BlackElo,ECO,Opening,Event,Site")
        self.assertEqual(len(lines), 4)
        self.assertTrue(lines[1].startswith("2026.11.03,alice,bob,1-0,1612,1580,C50,Italian Game"))

    def test_missing_header_is_blank(self):
        self.assertEqual(to_csv([{"White": "x"}]).splitlines()[1], ",x,,,,,,,,")

    def test_quotes_with_commas_are_escaped(self):
        out = to_csv([{"Event": "Open, round 3"}])
        self.assertIn('"Open, round 3"', out)

    def test_summary(self):
        s = summary(read_games(PGN), "Alice")
        self.assertEqual(s["white"], [1, 0, 1])  # beat bob, lost to carol
        self.assertEqual(s["black"], [0, 1, 0])  # drew bob


if __name__ == "__main__":
    unittest.main()
