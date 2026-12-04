import sqlite3

# подключаемся к базе
conn = sqlite3.connect("parking.db")
cur = conn.cursor()

# создаем таблицы: машины, места, въезды/выезды и шлагбаум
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


# чистим все таблицы и сбрасываем id чтобы опять с 1 шли
def clear():
    cur.execute("DELETE FROM events")
    cur.execute("DELETE FROM barrier")
    cur.execute("DELETE FROM spots")
    cur.execute("DELETE FROM cars")
    cur.execute("DELETE FROM sqlite_sequence")
    conn.commit()


# новое место, по умолчанию свободное
def add_spot():
    cur.execute("INSERT INTO spots (busy) VALUES (0)")
    conn.commit()


# добавляем машину по номеру
def add_car(plate):
    cur.execute("INSERT INTO cars (plate) VALUES (?)", (plate,))
    conn.commit()


# машина заехала: место занято + запись в журнал
def car_in(car_id, spot_id, time):
    cur.execute("UPDATE spots SET busy = 1, car_id = ? WHERE id = ?", (car_id, spot_id))
    cur.execute("INSERT INTO events (car_id, spot_id, type, time) VALUES (?, ?, 'въезд', ?)",
                (car_id, spot_id, time))
    conn.commit()


# машина выехала: узнаем какая стояла, освобождаем место и пишем в журнал
def car_out(spot_id, time):
    car_id = cur.execute("SELECT car_id FROM spots WHERE id = ?", (spot_id,)).fetchone()[0]
    cur.execute("UPDATE spots SET busy = 0, car_id = NULL WHERE id = ?", (spot_id,))
    cur.execute("INSERT INTO events (car_id, spot_id, type, time) VALUES (?, ?, 'выезд', ?)",
                (car_id, spot_id, time))
    conn.commit()


# записываем открыл/закрыл шлагбаум
def barrier(action, time):
    cur.execute("INSERT INTO barrier (action, time) VALUES (?, ?)", (action, time))
    conn.commit()


# все места с номерами машин, left join чтобы и свободные тоже были
def get_spots():
    return cur.execute("""SELECT spots.id, spots.busy, cars.plate FROM spots
                          LEFT JOIN cars ON spots.car_id = cars.id""").fetchall()


# дальше считалки для блока информация
def count_spots():
    return cur.execute("SELECT COUNT(*) FROM spots").fetchone()[0]


def count_free():
    return cur.execute("SELECT COUNT(*) FROM spots WHERE busy = 0").fetchone()[0]


def count_busy():
    return cur.execute("SELECT COUNT(*) FROM spots WHERE busy = 1").fetchone()[0]


def count_opens():
    return cur.execute("SELECT COUNT(*) FROM barrier WHERE action = 'открыт'").fetchone()[0]


# id свободных мест
def free_spots():
    return [row[0] for row in cur.execute("SELECT id FROM spots WHERE busy = 0").fetchall()]


# id занятых мест
def busy_spots():
    return [row[0] for row in cur.execute("SELECT id FROM spots WHERE busy = 1").fetchall()]


# машины которые щас не стоят на парковке
def free_cars():
    return [row[0] for row in cur.execute("""SELECT id FROM cars WHERE id NOT IN
                                             (SELECT car_id FROM spots WHERE car_id IS NOT NULL)""").fetchall()]