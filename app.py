from flask import Flask, render_template, session, request, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "kuliner_nusantara_secret"

foods = [
    {
        "name": "Rendang",
        "origin": "Sumatera Barat",
        "fact": "Rendang dimasak berjam-jam hingga bumbu meresap sempurna.",
        "image": "rendang.png"
    },
    {
        "name": "Pisang Ijo",
        "origin": "Sulawesi Selatan",
        "fact": "Pisang Ijo merupakan salah satu kuliner khas Makassar.",
        "image": "pisang_ijo.png"
    },
    {
        "name": "Kerak Telor",
        "origin": "Jakarta",
        "fact": "Kerak Telor menjadi makanan khas yang sering ditemukan saat perayaan budaya Betawi.",
        "image": "kerak_telor.png"
    },
    {
        "name": "Pempek",
        "origin": "Sumatera Selatan",
        "fact": "Pempek dibuat dari ikan dan tepung sagu.",
        "image": "pempek.png"
    },
    {
        "name": "Papeda",
        "origin": "Papua",
        "fact": "Papeda merupakan makanan pokok berbahan dasar sagu.",
        "image": "papeda.png"
    },
    {
        "name": "Bika Ambon",
        "origin": "Sumatera Utara",
        "fact": "Bika Ambon terkenal dengan teksturnya yang berongga.",
        "image": "bika_ambon.png"
    },
    {
        "name": "Ayam Taliwang",
        "origin": "Nusa Tenggara Barat",
        "fact": "Ayam Taliwang berasal dari Pulau Lombok.",
        "image": "ayam_taliwang.png"
    },
    {
        "name": "Gudeg",
        "origin": "Yogyakarta",
        "fact": "Gudeg dibuat dari nangka muda yang dimasak dalam waktu lama.",
        "image": "gudeg.png"
    },
    {
        "name": "Soto Banjar",
        "origin": "Kalimantan Selatan",
        "fact": "Soto Banjar memiliki aroma rempah yang khas.",
        "image": "soto_banjar.png"
    },
    {
        "name": "Rujak Cingur",
        "origin": "Jawa Timur",
        "fact": "Rujak Cingur menggunakan saus petis sebagai ciri khasnya.",
        "image": "rujak_cingur.png"
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/game")
def game():

    current_question = session.get("current_question", 0)

    if current_question >= len(foods):
        return redirect(url_for("result"))

    current_food = foods[current_question]

    options = [food["name"] for food in foods]

    random.shuffle(options)

    options = options[:4]

    if current_food["name"] not in options:
        options[0] = current_food["name"]

    random.shuffle(options)

    return render_template(
        "game.html",
        current_food=current_food,
        options=options,
        question_number=current_question + 1
    )

@app.route("/feedback")
def feedback():
    return render_template("feedback.html")

@app.route("/result")
def result():

    score = session.get("score", 0)

    return render_template(
        "result.html",
        score=score
    )

@app.route("/start-game")
def start_game():

    session["score"] = 0
    session["current_question"] = 0

    return redirect(url_for("game"))

@app.route("/check-answer", methods=["POST"])
def check_answer():

    current_question = session.get("current_question", 0)

    food = foods[current_question]

    answer = request.form.get("answer")

    is_correct = answer == food["name"]

    if is_correct:
        session["score"] = session.get("score", 0) + 1

    session["current_question"] = current_question + 1

    return render_template(
        "feedback.html",
        is_correct=is_correct,
        fact=food["fact"]
    )
if __name__ == "__main__":
    app.run(debug=True)