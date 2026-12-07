import os
import secrets

from flask import Flask, render_template, request, session

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

VALID_MOVES = {"k", "p", "s"}
MODE_NAMES = {
    "human": "Ihminen vs. ihminen",
    "easy": "Ihminen vs. helppo tekoäly",
    "hard": "Ihminen vs. vaikea tekoäly",
}
MOVE_RESULTS = {
    "tasapeli": "Tasapeli",
    "eka": "Ensimmäinen pelaaja voitti kierroksen",
    "toka": "Toinen pelaaja voitti kierroksen",
}


def reset_game(mode):
    session["mode"] = mode
    session["eka"] = 0
    session["toka"] = 0
    session["tasapelit"] = 0
    session["round"] = 0
    session["last"] = ""
    session["computer_move"] = ""
    session["ai_moves"] = []


def current_judge():
    return Tuomari(
        session.get("eka", 0),
        session.get("toka", 0),
        session.get("tasapelit", 0),
    )


def ai_move(mode, player_move):
    if mode == "easy":
        ai = Tekoaly()
        for _ in range(session["round"]):
            ai.anna_siirto()
        return ai.anna_siirto()

    ai = TekoalyParannettu(10)
    for previous_move in session.get("ai_moves", []):
        ai.aseta_siirto(previous_move)
    move = ai.anna_siirto()
    session["ai_moves"] = (session.get("ai_moves", []) + [player_move])[-10:]
    return move


def game_finished():
    return current_judge().peli_paattynyt()


def score_text():
    judge = current_judge()
    if judge.ekan_pisteet > judge.tokan_pisteet and judge.peli_paattynyt():
        return "Ensimmäinen pelaaja voitti!"
    if judge.tokan_pisteet > judge.ekan_pisteet and judge.peli_paattynyt():
        return "Toinen pelaaja voitti!"
    return ""


def save_judge(judge):
    session["eka"] = judge.ekan_pisteet
    session["toka"] = judge.tokan_pisteet
    session["tasapelit"] = judge.tasapelit


@app.route("/")
def index():
    mode = session.get("mode", "human")
    return render_template(
        "index.html",
        mode=mode,
        mode_name=MODE_NAMES[mode],
        eka=session.get("eka", 0),
        toka=session.get("toka", 0),
        tasapelit=session.get("tasapelit", 0),
        round_number=session.get("round", 0),
        last=session.get("last", ""),
        computer_move=session.get("computer_move", ""),
        finished=game_finished() if "mode" in session else False,
        winner=score_text() if "mode" in session else "",
    )


@app.route("/start", methods=["POST"])
def start():
    mode = request.form.get("mode", "human")
    if mode not in MODE_NAMES:
        mode = "human"
    reset_game(mode)
    return index()


@app.route("/play", methods=["POST"])
def play():
    if "mode" not in session:
        reset_game("human")
    if game_finished():
        return index()

    eka_move = request.form.get("eka_move", "").strip().lower()
    if eka_move not in VALID_MOVES:
        session["last"] = "Virheellinen syöte"
        return index()

    mode = session["mode"]
    if mode == "human":
        toka_move = request.form.get("toka_move", "").strip().lower()
        if toka_move not in VALID_MOVES:
            session["last"] = "Virheellinen syöte"
            return index()
    else:
        toka_move = ai_move(mode, eka_move)

    session["computer_move"] = toka_move if mode != "human" else ""
    judge = current_judge()
    result = judge.kirjaa_siirto(eka_move, toka_move)
    save_judge(judge)
    session["last"] = MOVE_RESULTS[result]
    session["round"] += 1
    return index()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False)
