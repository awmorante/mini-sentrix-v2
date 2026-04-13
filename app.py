from flask import Flask, render_template, request, redirect
from db.database import get_db, init_db
from services.decision import decidir_clasificacion

app = Flask(__name__)

init_db()


@app.route("/")
def index():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM incidents")
    incidents = cursor.fetchall()
    conn.close()

    return render_template("index.html", incidents=incidents)


@app.route("/add", methods=["POST"])
def add_incident():

    # 🧠 input del usuario (NO pisarlo después)
    user_mode = request.form.get("mode", "hybrid")
    title = request.form["title"]

    # 🧠 decisión del sistema
    tipo, prioridad, final_mode, score, raw = decidir_clasificacion(title, user_mode)

    # 🧠 guardar en DB
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO incidents (
            title, status, tipo, prioridad,
            mode, ai_score, ai_raw
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        title,
        "abierto",
        tipo,
        prioridad,
        final_mode,
        score,
        str(raw)
    ))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/update/<int:id>/<status>")
def update_status(id, status):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE incidents SET status=? WHERE id=?",
        (status, id)
    )

    conn.commit()
    conn.close()

    return redirect("/")
    
@app.route("/dashboard")
def dashboard():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, tipo, prioridad, mode, ai_score, status
        FROM incidents
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()
    conn.close()

    return render_template("dashboard.html", rows=rows)    


if __name__ == "__main__":
    app.run(debug=True)