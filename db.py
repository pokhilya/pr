import sqlite3

conn = sqlite3.connect("parking.db")
cur = conn.cursor()


def create_tables():
    cur.execute("""CREATE TABLE IF NOT EXISTS cars (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        plate TEXT NOT NULL)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS spots (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        busy INTEGER DEFAULT 0,
        car_id INTEGER REFERENCES cars(id))""")
    cur.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        car_id INTEGER REFERENCES cars(id),
        spot_id INTEGER REFERENCES spots(id),
        type TEXT,
        time TEXT)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS barrier (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        action TEXT,
        time TEXT)""")
    conn.commit()


def clear():
    cur.execute("DELETE FROM events")
    cur.execute("DELETE FROM barrier")
    cur.execute("DELETE FROM spots")
    cur.execute("DELETE FROM cars")
    cur.execute("DELETE FROM sqlite_sequence")
    conn.commit()


def add_spot():
    cur.execute("INSERT INTO spots (busy) VALUES (0)")
    conn.commit()


def add_car(plate):
    cur.execute("INSERT INTO cars (plate) VALUES (?)", (plate,))
    conn.commit()


def car_in(car_id, spot_id, time):
    cur.execute("UPDATE spots SET busy = 1, car_id = ? WHERE id = ?", (car_id, spot_id))
    cur.execute("INSERT INTO events (car_id, spot_id, type, time) VALUES (?, ?, 'въезд', ?)",
                (car_id, spot_id, time))
    conn.commit()


def car_out(spot_id, time):
    car_id = cur.execute("SELECT car_id FROM spots WHERE id = ?", (spot_id,)).fetchone()[0]
    cur.execute("UPDATE spots SET busy = 0, car_id = NULL WHERE id = ?", (spot_id,))
    cur.execute("INSERT INTO events (car_id, spot_id, type, time) VALUES (?, ?, 'выезд', ?)",
                (car_id, spot_id, time))
    conn.commit()


def barrier(action, time):
    cur.execute("INSERT INTO barrier (action, time) VALUES (?, ?)", (action, time))
    conn.commit()


def get_spots():
    return cur.execute("""SELECT spots.id, spots.busy, cars.plate FROM spots
                          LEFT JOIN cars ON spots.car_id = cars.id""").fetchall()


def count_spots():
    return cur.execute("SELECT COUNT(*) FROM spots").fetchone()[0]


def count_free():
    return cur.execute("SELECT COUNT(*) FROM spots WHERE busy = 0").fetchone()[0]


def count_busy():
    return cur.execute("SELECT COUNT(*) FROM spots WHERE busy = 1").fetchone()[0]


def count_opens():
    return cur.execute("SELECT COUNT(*) FROM barrier WHERE action = 'открыт'").fetchone()[0]


def free_spots():
    return [row[0] for row in cur.execute("SELECT id FROM spots WHERE busy = 0").fetchall()]


def busy_spots():
    return [row[0] for row in cur.execute("SELECT id FROM spots WHERE busy = 1").fetchall()]


def free_cars():
    return [row[0] for row in cur.execute("""SELECT id FROM cars WHERE id NOT IN
                                             (SELECT car_id FROM spots WHERE car_id IS NOT NULL)""").fetchall()]
