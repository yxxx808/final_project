from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "quiz_secret"

questions = [
    {
        "question": "Was ist die Hauptstadt von Deutschland?",
        "options": ["München", "Berlin", "Hamburg", "Köln"],
        "answer": "Berlin"
    },
    {
        "question": "Welche Programmiersprache nutzt CS50 primär?",
        "options": ["Python", "C", "Java", "HTML"],
        "answer": "C"
    },
    {
        "question": "Wofür steht HTML?",
        "options": [
            "How To Make Language",
            "Hyper Text Markup Language",
            "Hotmail",
            "Hyper Transfer Mail Language"
        ],
        "answer": "Hyper Text Markup Language"
    }
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Mini-Quiz</title>
</head>
<body>
    <h1>Mini-Quiz</h1>
    {% if question %}
        <form method="POST">
            <p>{{ question['question'] }}</p>
            {% for option in question['options'] %}
                <label><input type="radio" name="answer" value="{{ option }}" required> {{ option }}</label><br>
            {% endfor %}
            <button type="submit">Weiter</button>
        </form>
    {% else %}
        <h2>Du hast {{ score }} von {{ total }} richtig!</h2>
        <a href="/reset">Nochmal spielen</a>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def quiz():
    if "current" not in session:
        session["current"] = 0
        session["score"] = 0

    current = session["current"]

    if request.method == "POST":
        selected = request.form.get("answer")
        if selected == questions[current]["answer"]:
            session["score"] += 1
        session["current"] += 1

    current = session["current"]

    if current < len(questions):
        return render_template_string(HTML_TEMPLATE, question=questions[current])
    else:
        return render_template_string(HTML_TEMPLATE, question=None, score=session["score"], total=len(questions))

@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for("quiz"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)