import pytest

from app import app


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def start(client, mode):
    client.post("/start", data={"mode": mode})


def test_starts_on_main_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Kivi-paperi-sakset" in response.get_data(as_text=True)


def test_invalid_move_does_not_change_score(client):
    start(client, "easy")
    response = client.post("/play", data={"eka_move": "x"})
    assert "Virheellinen syöte" in response.get_data(as_text=True)
    assert "Pelitilanne: 0 - 0" in response.get_data(as_text=True)


def test_human_game_uses_two_moves(client):
    start(client, "human")
    response = client.post("/play", data={"eka_move": "k", "toka_move": "s"})
    assert "Ensimmäinen pelaaja voitti kierroksen" in response.get_data(as_text=True)
    assert "Pelitilanne: 1 - 0" in response.get_data(as_text=True)


def test_game_needs_two_point_lead(client):
    start(client, "human")
    for moves in [
        ("k", "s"),
        ("k", "s"),
        ("k", "k"),
        ("s", "k"),
    ]:
        client.post("/play", data={"eka_move": moves[0], "toka_move": moves[1]})
    response = client.get("/")
    assert "winner" not in response.get_data(as_text=True)
    assert "Pelitilanne: 2 - 1" in response.get_data(as_text=True)

    for moves in [("k", "s"), ("k", "s")]:
        response = client.post("/play", data={"eka_move": moves[0], "toka_move": moves[1]})
    assert "Ensimmäinen pelaaja voitti!" in response.get_data(as_text=True)
