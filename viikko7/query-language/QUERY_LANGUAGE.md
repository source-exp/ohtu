# Query language

`parse(query_string)` in `src/query_parser.py` turns a query into a matcher. The
returned matcher can be passed to `Statistics.matches` or tested directly with
`.test(player)`.

## Grammar

The language supports these predicates:

```text
team = IDENT
ATTR >= INT
ATTR < INT
```

Queries join predicates with lowercase `and` and `or`. `and` has higher
precedence than `or`. Parentheses are not part of the language. `IDENT` is a
single identifier beginning with a letter or underscore and continuing with
letters, digits, or underscores. `INT` is a non-negative integer. The supported
attributes are `goals`, `assists`, and `points`; `team` only supports `=`.
Attribute names and boolean operators are case-sensitive.

The parser follows this grammar:

```mermaid
flowchart TD
    Query --> OrExpression
    OrExpression --> AndExpression
    OrExpression -->|or| AndExpression
    AndExpression --> Predicate
    AndExpression -->|and| Predicate
    Predicate --> TeamPredicate["team = IDENT"]
    Predicate --> AtLeastPredicate["ATTR >= INT"]
    Predicate --> FewerThanPredicate["ATTR < INT"]
```

The precedence order is:

```mermaid
flowchart TD
    Predicate --> AND["and"]
    AND --> OR["or"]
```

## Required examples

```text
team = NYR and goals >= 10 and goals < 20
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

The first query matches NYR players with at least 10 goals and fewer than 20.
The second matches either PHI players with at least 10 assists and fewer than
10 goals, or EDM players with at least 50 points. In each query the `and`
predicates form a branch; `or` combines branches.

## Implementation and errors

The parser builds predicates through the immutable `QueryBuilder` methods
`plays_in`, `has_at_least`, and `has_fewer_than`. It builds each conjunction
independently, then uses `QueryBuilder.one_of` to combine OR branches. The
existing matcher classes evaluate the resulting matcher tree.

Malformed input, unsupported attributes or operators, and unexpected trailing
tokens raise `ValueError` with a brief explanation and, where applicable, the
character position. Empty queries are rejected.

Example:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
if matcher.test(player):
    print(player)
```
