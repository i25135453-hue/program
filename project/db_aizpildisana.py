import sqlite3

def init_db():
    conn = sqlite3.connect("films.db")
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS Films")
    cursor.execute("DROP TABLE IF EXISTS Zanrs")
    cursor.execute("DROP TABLE IF EXISTS Valsts")

    cursor.execute("CREATE TABLE Zanrs (zanrs_id INTEGER PRIMARY KEY, zanrs TEXT)")
    zanri = [
        (1, 'Action'), (2, 'Comedy'), (3, 'Drama'), (4, 'Horror'), (5, 'Sci-Fi'),
        (6, 'Fantasy'), (7, 'Thriller'), (8, 'Documentary'), (9, 'Animation'),
        (10, 'Adventure'), (11, 'Crime'), (12, 'Romance')
    ]
    cursor.executemany("INSERT INTO Zanrs VALUES (?,?)", zanri)

    cursor.execute("CREATE TABLE Valsts (valsts_id INTEGER PRIMARY KEY, valsts TEXT)")
    valstis = [
        (1, 'USA'), (2, 'Latvia'), (3, 'France'), (4, 'UK'), (5, 'Germany'),
        (6, 'Japan'), (7, 'South Korea'), (8, 'Canada'), (9, 'Italy'),
        (10, 'Spain'), (11, 'Poland'), (12, 'Australia')
    ]
    cursor.executemany("INSERT INTO Valsts VALUES (?,?)", valstis)

    cursor.execute("""
        CREATE TABLE Films (
            id_films INTEGER PRIMARY KEY AUTOINCREMENT,
            films_nosaukums TEXT,
            gads INTEGER,
            zanrs_id INTEGER,
            valsts_id INTEGER,
            FOREIGN KEY (zanrs_id) REFERENCES Zanrs(zanrs_id),
            FOREIGN KEY (valsts_id) REFERENCES Valsts(valsts_id)
        )
    """)

    cursor.execute("INSERT INTO Films (films_nosaukums, gads, zanrs_id, valsts_id) VALUES (?,?,?,?)", 
                   ("Inception", 2010, 1, 1))
    

    conn.commit()
    conn.close()
   

if __name__ == "__main__":
    init_db()