from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from datetime import timedelta
import sqlite3
import os
from werkzeug.utils import secure_filename

from ai_engine import get_farmer_answer, get_market_and_diary, parse_market_data
from detection.image_detector import predict_disease

app = Flask(__name__, template_folder="views")

# 🔐 Secret key
app.secret_key = "farmer_secret_key_123"

# ⏳ Session lifetime
app.permanent_session_lifetime = timedelta(hours=5)

DB_NAME = "database.db"

# 📁 Upload folder
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# -----------------------------
# DATABASE
# -----------------------------
def get_db_connection():
    return sqlite3.connect(DB_NAME)


def save_query(question, answer, crop, category, season, location):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO queries (question, answer, crop, category, season, location)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (question, answer, crop, category, season, location))

    conn.commit()
    conn.close()


# -----------------------------
# ROOT
# -----------------------------
@app.route("/")
def root():
    if "user" in session:
        return redirect(url_for("home"))
    return redirect(url_for("login"))


# -----------------------------
# LOGIN
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if "user" in session:
        return redirect(url_for("home"))

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )
        user = cur.fetchone()
        conn.close()

        if user:
            session["user"] = username
            session.permanent = True
            return redirect(url_for("home"))
        else:
            return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


# -----------------------------
# REGISTER
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        try:
            conn = get_db_connection()
            cur = conn.cursor()

            cur.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )

            conn.commit()
            conn.close()

            return redirect(url_for("login"))

        except:
            return render_template("register.html", error="Username already exists")

    return render_template("register.html")


# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# -----------------------------
# HOME (POST → REDIRECT)
# -----------------------------
@app.route("/home", methods=["GET", "POST"])
def home():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        query = request.form["query"]
        language = request.form["language"]

        crop = request.form.get("crop")
        if crop == "Other":
            crop = request.form.get("other_crop", "Other")

        category = request.form["category"]
        season = request.form["season"]
        location = request.form["location"]

        # 🤖 AI Advisory
        solution = get_farmer_answer(
            query, language, crop, category, season, location
        ) or "⚠ Unable to generate advice"

        # 💰 Market + Diary
        raw_market = get_market_and_diary(crop, location) or ""
        market_data = parse_market_data(raw_market, location)

        # 💾 Save history
        save_query(query, solution, crop, category, season, location)

        # Store result in session
        session["result_data"] = {
            "query": query,
            "solution": solution,
            "market_data": market_data,
            "language": language
        }

        return redirect(url_for("result"))

    return render_template("index1.html")


# -----------------------------
# RESULT PAGE
# -----------------------------
@app.route("/result")
def result():

    if "user" not in session:
        return redirect(url_for("login"))

    data = session.get("result_data")

    if not data:
        return redirect(url_for("home"))

    return render_template(
        "result1.html",
        query=data["query"],
        solution=data["solution"],
        market_data=data["market_data"],
        language=data["language"]
    )


# -----------------------------
# IMAGE DETECTION (🔥 FINAL FIXED)
# -----------------------------
@app.route("/detect_disease", methods=["POST"])
def detect_disease():

    if "user" not in session:
        return jsonify({"error": "Session expired"})

    file = request.files.get("image")

    if not file:
        return jsonify({"error": "No image uploaded"})

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    file.save(filepath)

    try:
        prediction = predict_disease(filepath)

        # 🔥 REMOVE CONFIDENCE %
        if isinstance(prediction, str) and "(" in prediction:
            prediction = prediction.split("(")[0].strip()

    except Exception as e:
        return jsonify({"error": str(e)})

    return jsonify({
        "prediction": prediction,
        "image_path": "/" + filepath
    })


# -----------------------------
# HISTORY
# -----------------------------
@app.route("/history")
def history():

    if "user" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM queries ORDER BY rowid DESC")
    rows = cur.fetchall()

    conn.close()

    return render_template("history.html", rows=rows)


# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)git add .