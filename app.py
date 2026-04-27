from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/reserve", methods=["GET", "POST"])
def reserve():
    if request.method == "POST":
        name = request.form["name"]
        check_in = request.form["check_in"]
        check_out = request.form["check_out"]
        room_type = request.form["room_type"]

        conn = get_db()
        conn.execute(
            "INSERT INTO reservations (name, check_in, check_out, room_type) VALUES (?, ?, ?, ?)",
            (name, check_in, check_out, room_type)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("confirm", name=name, check_in=check_in, check_out=check_out, room_type=room_type))

    return render_template("reserve.html")

@app.route("/confirm")
def confirm():
    name = request.args.get("name")
    check_in = request.args.get("check_in")
    check_out = request.args.get("check_out")
    room_type = request.args.get("room_type")
    return render_template("confirm.html", name=name, check_in=check_in, check_out=check_out, room_type=room_type)

@app.route("/manager")
def manager():
    return render_template("manager.html")

@app.route("/list")
def list_reservations():
    conn = get_db()
    rows = conn.execute("SELECT * FROM reservations").fetchall()
    conn.close()
    return render_template("list.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=True)
