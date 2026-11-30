from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = tuple(matchers)

    def plays_in(self, team):
        return QueryBuilder(self._matchers + (PlaysIn(team),))

    def has_at_least(self, value, attr):
        return QueryBuilder(self._matchers + (HasAtLeast(value, attr),))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(self._matchers + (HasFewerThan(value, attr),))

    def one_of(self, *matchers):
        alternatives = tuple(
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        )
        return QueryBuilder(self._matchers + (Or(*alternatives),))

    def build(self):
        if not self._matchers:
            return All()
        return And(*self._matchers)
