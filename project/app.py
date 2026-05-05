from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("films.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def sakums():
    return render_template("index.html")

@app.route("/filmas")
def radit_filmas():
    izveletais_zanrs = request.args.get('zanrs')
    izveletais_gads = request.args.get('gads')
    sort_column = request.args.get('order_by', 'id_films')
    sort_direction = request.args.get('sort', 'asc')

    conn = get_db()
    cursor = conn.cursor()
    
    sql = """
    SELECT Films.id_films, Films.films_nosaukums, Films.gads, 
           Zanrs.zanrs, Valsts.valsts
    FROM Films
    LEFT JOIN Zanrs ON Films.zanrs_id = Zanrs.zanrs_id
    LEFT JOIN Valsts ON Films.valsts_id = Valsts.valsts_id
    WHERE 1=1
    """
    
    params = []
    if izveletais_zanrs:
        sql += " AND Films.zanrs_id = ?"
        params.append(izveletais_zanrs)
    if izveletais_gads:
        sql += " AND Films.gads = ?"
        params.append(izveletais_gads)
    if sort_direction not in ['asc', 'desc']:
        sort_direction = 'asc'
    allowed_columns = ['id_films', 'films_nosaukums', 'gads']
    if sort_column not in allowed_columns:
        sort_column = 'id_films'
    sql += f" ORDER BY Films.{sort_column} {sort_direction}"

    cursor.execute(sql, params)
    films = cursor.fetchall()
    
    
    cursor.execute("SELECT * FROM Zanrs")
    zanri = cursor.fetchall()
    conn.close()

    
    next_sort = 'desc' if sort_direction == 'asc' else 'asc'

    return render_template("filmas.html", 
                           films=films, 
                           zanri=zanri, 
                           next_sort=next_sort, 
                           current_sort=sort_direction)

@app.route("/pievienot", methods=["GET", "POST"])
def pievienot_filmu():
    if request.method == "POST":
        nosaukums = request.form["nosaukums"]
        zanrs = request.form["zanrs"]
        valsts = request.form["valsts"]
        gads = request.form["gads"] 
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Films (zanrs_id, valsts_id, gads, films_nosaukums) VALUES (?, ?, ?, ?)", 
                       (zanrs, valsts, gads, nosaukums))
        conn.commit()
        conn.close()
        return redirect(url_for("radit_filmas"))
    return render_template("pievienot_filmu.html")


@app.route("/dzest/<int:id>")
def dzest_filmu(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Films WHERE id_films = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("radit_filmas"))

if __name__ == "__main__":
    app.run(debug=True)