from pathlib import Path

from mcp.server import MCPServer

from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics


URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))
mcp = MCPServer("NHL-tilastot")
LOG_FILE = Path(__file__).parent.parent / "mcp.log"


def log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        print(message, file=log_file)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers(how_many={how_many})")
    if how_many < 1:
        raise ValueError("how_many must be at least 1")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return every NHL 2024-25 player in the given team abbreviation, for example NYR or EDM."""
    log(f"team_players(team={team!r})")
    if not team or len(team.strip()) > 5:
        raise ValueError("team must be a valid NHL team abbreviation")
    return [str(player) for player in stats.team(team.strip().upper())]


@mcp.tool()
def query_players(query: str) -> str:
    """Return players matching query-language syntax.

    Syntax: team=NYR, goals>=10, goals<20, assists>=20, points>=30.
    Combine predicates with and. Separate alternatives with or.
    Examples: "team=NYR and goals>=10 and goals<20";
    "team=EDM and points>=50".
    """
    log(f"query_players(query={query!r})")
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    matcher = parse(query.strip())
    return "\n".join(str(player) for player in stats.matches(matcher))


if __name__ == "__main__":
    mcp.run()
