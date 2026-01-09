from flask import Flask, render_template
from user.users import users_bp


app = Flask(__name__)
app.register_blueprint(users_bp)

app.config["CSRF_ENABLED"] = True
app.config["SECRET_KEY"] = "ljksdflkjsdljk"


questions = [
    {"id": 1, "question": "How to install python?", "text": "Я не понимвю как установить пайтон"}, 
    {"id": 2, "question": "Что такое Flask?", "text": "Как работать с фласком?"}
            ]

answers = [
    {"id": 1, "qid": 1, "answer": "ДЛОФЫДЛОФВдлдлфы"},
]


@app.route("/")
def main():
    return render_template('index.html', questions=questions, answers=answers)


@app.route("/question/<int:pk>")
def get_exact_question(pk):
    exact_question = [i for i in questions if i["id"] == pk]
    exact_question2 = next(i for i in questions if i["id"] == pk)
    print(exact_question)
    exact_answer = [i for i in answers if i["qid"] == pk]
    print(exact_answer)
    return render_template("exact_question.html", question=exact_question2, 
    answers=exact_answer)


@app.route("/user/<int:id>")
def get_user(id):
    return f"Your user id is {id}"




app.run(debug=True)
