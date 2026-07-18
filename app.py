from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():

    title = request.form["title"]

    task = Task(title=title)

    db.session.add(task)

    db.session.commit()

    return redirect("/")


@app.route("/complete/<int:id>")
def complete(id):

    task = Task.query.get(id)

    task.completed = True

    db.session.commit()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete(id):

    task = Task.query.get(id)

    db.session.delete(task)

    db.session.commit()

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
