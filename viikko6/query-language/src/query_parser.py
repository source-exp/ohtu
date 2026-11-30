import re
from dataclasses import dataclass

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(
    r"(?P<GE>>=)|"
    r"(?P<LT><)|"
    r"(?P<EQ>=)|"
    r"(?P<INT>\d+)|"
    r"(?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)"
)
_ATTRIBUTES = {"goals", "assists", "points"}


@dataclass(frozen=True)
class _Token:
    kind: str
    value: str
    position: int


def _tokenize(query_string):
    tokens = []
    position = 0

    while position < len(query_string):
        while position < len(query_string) and query_string[position].isspace():
            position += 1
        if position == len(query_string):
            break

        match = _TOKEN_PATTERN.match(query_string, position)
        if match is None:
            raise ValueError(
                f"Unexpected character {query_string[position]!r} "
                f"at position {position}."
            )

        kind = match.lastgroup
        value = match.group()
        if kind == "IDENT" and value in {"and", "or"}:
            kind = value.upper()

        tokens.append(_Token(kind, value, position))
        position = match.end()

        while position < len(query_string) and query_string[position].isspace():
            position += 1

    return tokens


class _Parser:
    def __init__(self, query_string, tokens):
        self._query_string = query_string
        self._tokens = tokens
        self._index = 0

    def parse(self):
        if not self._tokens:
            raise ValueError("Query is empty; expected a predicate.")

        branches = [self._parse_and()]
        while self._match("OR"):
            self._index += 1
            branches.append(self._parse_and())

        if self._current() is not None:
            token = self._current()
            raise ValueError(
                f"Unexpected token {token.value!r} at position {token.position}; "
                "expected 'and', 'or', or the end of the query."
            )

        if len(branches) == 1:
            return branches[0].build()

        return QueryBuilder().one_of(*branches).build()

    def _parse_and(self):
        builder = QueryBuilder()
        builder = self._add_predicate(builder)

        while self._match("AND"):
            self._index += 1
            builder = self._add_predicate(builder)

        return builder

    def _add_predicate(self, builder):
        attribute = self._expect("IDENT", "a predicate attribute").value
        operator = self._current()
        if operator is None or operator.kind not in {"EQ", "GE", "LT"}:
            self._raise_expected("an operator ('=', '>=', or '<')")
        self._index += 1

        if attribute == "team":
            if operator.kind != "EQ":
                raise ValueError(
                    f"Attribute 'team' only supports '=' at position "
                    f"{operator.position}."
                )
            team = self._expect("IDENT", "a team identifier").value
            return builder.plays_in(team)

        if attribute not in _ATTRIBUTES:
            raise ValueError(
                f"Unsupported attribute {attribute!r} at position "
                f"{self._tokens[self._index - 2].position}."
            )
        if operator.kind == "EQ":
            raise ValueError(
                f"Attribute {attribute!r} does not support '=' at position "
                f"{operator.position}."
            )

        value_token = self._expect("INT", "a non-negative integer")
        value = int(value_token.value)
        if operator.kind == "GE":
            return builder.has_at_least(value, attribute)
        return builder.has_fewer_than(value, attribute)

    def _expect(self, kind, expected):
        token = self._current()
        if token is None or token.kind != kind:
            self._raise_expected(expected)
        self._index += 1
        return token

    def _raise_expected(self, expected):
        token = self._current()
        position = len(self._query_string) if token is None else token.position
        received = "end of query" if token is None else repr(token.value)
        raise ValueError(
            f"Expected {expected} at position {position}, received {received}."
        )

    def _current(self):
        if self._index >= len(self._tokens):
            return None
        return self._tokens[self._index]

    def _match(self, kind):
        token = self._current()
        return token is not None and token.kind == kind


def parse(query_string):
    """Parse a query-language string and return its matcher."""
    if not isinstance(query_string, str):
        raise ValueError("Query must be a string.")

    tokens = _tokenize(query_string)
    return _Parser(query_string, tokens).parse()
