from flask import Flask, render_template, request, session

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu


app = Flask(__name__)
app.secret_key = "development-only-change-before-production"

VALID_MOVES = {"k", "p", "s"}
MODE_NAMES = {
    "human": "Ihminen vs. ihminen",
    "easy": "Ihminen vs. helppo tekoäly",
    "hard": "Ihminen vs. vaikea tekoäly",
}


def reset_game(mode):
    session["mode"] = mode
    session["eka"] = 0
    session["toka"] = 0
    session["tasapelit"] = 0
    session["round"] = 0
    session["last"] = ""
    session["computer_move"] = ""
    session.pop("ai_easy", None)
    session.pop("ai_hard_memory", None)
    if mode == "easy":
        app.extensions["easy_ai"] = Tekoaly()
    elif mode == "hard":
        app.extensions["hard_ai"] = TekoalyParannettu(10)


def easy_ai_move():
    if "easy_ai" not in app.extensions:
        app.extensions["easy_ai"] = Tekoaly()
    return app.extensions["easy_ai"].anna_siirto()


def hard_ai_move(player_move):
    if "hard_ai" not in app.extensions:
        app.extensions["hard_ai"] = TekoalyParannettu(10)
    ai = app.extensions["hard_ai"]
    move = ai.anna_siirto()
    ai.aseta_siirto(player_move)
    return move


def game_finished():
    eka = session["eka"]
    toka = session["toka"]
    return (eka >= 3 and eka - toka >= 2) or (toka >= 3 and toka - eka >= 2)


def score_text():
    if session["eka"] > session["toka"] and game_finished():
        return "Ensimmäinen pelaaja voitti!"
    if session["toka"] > session["eka"] and game_finished():
        return "Toinen pelaaja voitti!"
    return ""


def judge_move(eka_move, toka_move):
    if eka_move == toka_move:
        session["tasapelit"] += 1
        session["last"] = "Tasapeli"
        return
    if (
        (eka_move == "k" and toka_move == "s")
        or (eka_move == "s" and toka_move == "p")
        or (eka_move == "p" and toka_move == "k")
    ):
        session["eka"] += 1
        session["last"] = "Ensimmäinen pelaaja voitti kierroksen"
    else:
        session["toka"] += 1
        session["last"] = "Toinen pelaaja voitti kierroksen"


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
    elif mode == "easy":
        toka_move = easy_ai_move()
    else:
        toka_move = hard_ai_move(eka_move)

    session["computer_move"] = toka_move if mode != "human" else ""
    judge_move(eka_move, toka_move)
    session["round"] += 1
    return index()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False)
