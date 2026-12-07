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
        ("k", "p"),
        ("k", "s"),
        ("k", "p"),
        ("k", "s"),
    ]:
        client.post("/play", data={"eka_move": moves[0], "toka_move": moves[1]})
    response = client.get("/")
    assert "winner" not in response.get_data(as_text=True)
    assert "Pelitilanne: 3 - 2" in response.get_data(as_text=True)

    response = client.post("/play", data={"eka_move": "k", "toka_move": "s"})
    assert "Pelitilanne: 4 - 2" in response.get_data(as_text=True)
    assert "Ensimmäinen pelaaja voitti!" in response.get_data(as_text=True)


def test_ai_game_modes_work_and_do_not_share_state(client):
    another_client = app.test_client()
    for mode, move, score, computer_move in (
        ("easy", "k", "0 - 1", "p"),
        ("hard", "p", "1 - 0", "k"),
    ):
        start(client, mode)
        start(another_client, mode)
        response = client.post("/play", data={"eka_move": move})
        other_response = another_client.post("/play", data={"eka_move": move})
        html = response.get_data(as_text=True)
        other_html = other_response.get_data(as_text=True)
        assert f"Tietokone valitsi: {computer_move}" in html
        assert f"Tietokone valitsi: {computer_move}" in other_html
        assert f"Pelitilanne: {score}" in html
        assert f"Pelitilanne: {score}" in other_html


def test_hard_ai_memory_is_isolated_between_sessions(client):
    another_client = app.test_client()
    start(client, "hard")
    start(another_client, "hard")

    for move, other_move, expected, other_expected in zip(
        ("k", "k", "k"),
        ("p", "p", "p"),
        ("k", "k", "p"),
        ("k", "k", "s"),
    ):
        response = client.post("/play", data={"eka_move": move})
        other_response = another_client.post("/play", data={"eka_move": other_move})
        assert f"Tietokone valitsi: {expected}" in response.get_data(as_text=True)
        assert f"Tietokone valitsi: {other_expected}" in other_response.get_data(as_text=True)
