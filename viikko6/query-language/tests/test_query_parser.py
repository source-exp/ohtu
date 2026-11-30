import unittest

from player import Player
from query_builder import QueryBuilder
from query_parser import parse


class QueryParserTests(unittest.TestCase):
    def test_first_assignment_query_returns_exact_matches(self):
        query = "team = NYR and goals >= 10 and goals < 20"
        players = [
            Player("NYR below", "NYR", 9, 0),
            Player("NYR lower bound", "NYR", 10, 0),
            Player("NYR upper range", "NYR", 19, 0),
            Player("NYR excluded bound", "NYR", 20, 0),
            Player("Other team", "BOS", 15, 0),
        ]

        matches = [player.name for player in players if parse(query).test(player)]

        self.assertEqual(matches, ["NYR lower bound", "NYR upper range"])

    def test_second_assignment_query_returns_exact_matches(self):
        query = (
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )
        players = [
            Player("PHI qualifies", "PHI", 9, 10),
            Player("PHI goals boundary", "PHI", 10, 10),
            Player("PHI assists below", "PHI", 9, 9),
            Player("EDM qualifies", "EDM", 20, 30),
            Player("EDM points below", "EDM", 20, 29),
            Player("Other team", "BOS", 30, 30),
        ]

        matches = [player.name for player in players if parse(query).test(player)]

        self.assertEqual(matches, ["PHI qualifies", "EDM qualifies"])

    def test_and_precedes_or(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )

        self.assertTrue(matcher.test(Player("EDM", "EDM", 20, 30)))
        self.assertFalse(matcher.test(Player("PHI", "PHI", 10, 10)))

    def test_comparison_boundaries(self):
        matcher = parse("goals >= 10 and goals < 20")

        self.assertFalse(matcher.test(Player("Below", "NYR", 9, 0)))
        self.assertTrue(matcher.test(Player("Lower bound", "NYR", 10, 0)))
        self.assertTrue(matcher.test(Player("Inside", "NYR", 19, 0)))
        self.assertFalse(matcher.test(Player("Upper bound", "NYR", 20, 0)))

    def test_leading_and_trailing_whitespace_is_ignored(self):
        matcher = parse("  team = NYR and goals >= 10  ")

        self.assertTrue(matcher.test(Player("NYR", "NYR", 10, 0)))

    def test_shared_query_builder_branches_do_not_leak_predicates(self):
        query = QueryBuilder()
        matcher = query.one_of(
            query.plays_in("NYR").has_at_least(10, "goals"),
            query.plays_in("BOS").has_at_least(4, "assists"),
        ).build()

        self.assertTrue(matcher.test(Player("NYR match", "NYR", 10, 0)))
        self.assertTrue(matcher.test(Player("BOS match", "BOS", 0, 4)))
        self.assertFalse(matcher.test(Player("NYR below", "NYR", 9, 0)))
        self.assertFalse(matcher.test(Player("BOS below", "BOS", 0, 3)))

    def test_malformed_queries_raise_useful_value_errors(self):
        invalid_queries = [
            "",
            "   ",
            "team =",
            "team = NYR and",
            "team = NYR or or team = BOS",
            "team = NYR trailing",
            "team != NYR",
            "goals = 10",
            "team >= 10",
            "points >= -1",
            "assists >= 2.5",
            "team = NYR AND goals >= 10",
            "(team = NYR)",
        ]

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_unsupported_attribute_is_named_in_error(self):
        with self.assertRaisesRegex(ValueError, "Unsupported attribute 'saves'"):
            parse("saves >= 10")

    def test_trailing_input_error_includes_position(self):
        with self.assertRaisesRegex(ValueError, "position"):
            parse("team = NYR unexpected")

    def test_non_string_query_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "must be a string"):
            parse(None)


if __name__ == "__main__":
    unittest.main()
