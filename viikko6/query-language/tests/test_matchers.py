import unittest

from matchers import (
    All,
    And,
    HasAtLeast,
    HasFewerThan,
    Not,
    Or,
    PlaysIn,
)
from player import Player
from query_builder import QueryBuilder


class MatcherTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Player One", "NYR", 10, 15)
        self.other_player = Player("Player Two", "BOS", 3, 4)

    def test_all_matches_any_player(self):
        self.assertTrue(All().test(self.player))
        self.assertTrue(All().test(self.other_player))

    def test_not_inverts_a_matcher(self):
        self.assertFalse(Not(PlaysIn("NYR")).test(self.player))
        self.assertTrue(Not(PlaysIn("NYR")).test(self.other_player))

    def test_has_fewer_than_uses_a_strict_comparison(self):
        self.assertTrue(HasFewerThan(11, "goals").test(self.player))
        self.assertFalse(HasFewerThan(10, "goals").test(self.player))
        self.assertFalse(HasFewerThan(9, "goals").test(self.player))

    def test_or_matches_when_any_matcher_matches(self):
        matcher = Or(PlaysIn("BOS"), HasAtLeast(10, "goals"))
        self.assertTrue(matcher.test(self.player))
        self.assertTrue(matcher.test(self.other_player))
        self.assertFalse(Or(PlaysIn("MTL"), HasAtLeast(20, "goals")).test(self.player))
        self.assertFalse(Or().test(self.player))

    def test_and_keeps_existing_behavior_and_empty_and_matches_all(self):
        self.assertTrue(And(PlaysIn("NYR"), HasAtLeast(10, "goals")).test(self.player))
        self.assertFalse(And(PlaysIn("NYR"), HasAtLeast(11, "goals")).test(self.player))
        self.assertTrue(And().test(self.player))

    def test_compound_matchers_can_be_nested(self):
        matcher = And(
            Not(PlaysIn("BOS")),
            Or(PlaysIn("NYR"), And(HasAtLeast(3, "goals"), HasAtLeast(4, "assists"))),
        )
        self.assertTrue(matcher.test(self.player))
        self.assertFalse(matcher.test(self.other_player))


class QueryBuilderTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Player One", "NYR", 10, 15)
        self.other_player = Player("Player Two", "BOS", 3, 4)

    def test_builder_chains_predicates_with_and(self):
        builder = QueryBuilder()
        builder = (
            builder
            .plays_in("NYR")
            .has_at_least(10, "goals")
            .has_fewer_than(16, "assists")
        )

        matcher = builder.build()
        self.assertTrue(matcher.test(self.player))
        self.assertFalse(matcher.test(self.other_player))

    def test_empty_builder_matches_every_player(self):
        matcher = QueryBuilder().build()

        self.assertTrue(matcher.test(self.player))
        self.assertTrue(matcher.test(self.other_player))

    def test_one_of_accepts_independent_builder_branches(self):
        query = QueryBuilder()
        matcher = query.one_of(
            query.plays_in("NYR").has_at_least(10, "goals"),
            query.plays_in("BOS").has_at_least(4, "assists"),
        ).build()

        self.assertTrue(matcher.test(self.player))
        self.assertTrue(matcher.test(self.other_player))
        self.assertFalse(
            matcher.test(Player("Player Three", "NYR", 9, 15))
        )
        self.assertFalse(
            matcher.test(Player("Player Four", "BOS", 10, 3))
        )

    def test_one_of_adds_an_or_clause_within_the_and_query(self):
        matcher = (
            QueryBuilder()
            .plays_in("NYR")
            .one_of(HasAtLeast(10, "goals"), HasAtLeast(15, "assists"))
            .build()
        )

        self.assertTrue(matcher.test(self.player))
        self.assertFalse(matcher.test(self.other_player))
        self.assertFalse(
            QueryBuilder()
            .plays_in("BOS")
            .one_of(HasAtLeast(10, "goals"), HasAtLeast(15, "assists"))
            .build()
            .test(self.player)
        )

    def test_one_of_with_no_matchers_is_false(self):
        self.assertFalse(QueryBuilder().one_of().build().test(self.player))

    def test_builder_can_mix_nested_matchers_with_its_and_clauses(self):
        matcher = (
            QueryBuilder()
            .plays_in("NYR")
            .one_of(
                Not(HasFewerThan(10, "goals")),
                And(HasAtLeast(15, "assists"), PlaysIn("BOS")),
            )
            .has_fewer_than(11, "goals")
            .build()
        )
        self.assertTrue(matcher.test(self.player))
        self.assertFalse(matcher.test(self.other_player))


if __name__ == "__main__":
    unittest.main()
