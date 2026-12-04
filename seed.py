import random
from datetime import datetime, timedelta
import db

letters = "АВЕКМНОРСТУХ"

def random_plate():
    return (random.choice(letters) + str(random.randint(100, 999))
            + random.choice(letters) + random.choice(letters) + " 16")

def fill():
    db.create_tables()
    db.clear()

    for i in range(3):
        db.add_spot()
    for i in range(10):
        db.add_car(random_plate())

    time = datetime.now() - timedelta(days=3)
    for i in range(40):
        time += timedelta(minutes=random.randint(10, 120))
        t = time.strftime("%Y-%m-%d %H:%M:%S")
        free = db.free_spots()
        busy = db.busy_spots()

        if free and (not busy or random.randint(0, 1) == 0):
            db.barrier("открыт", t)
            db.car_in(random.choice(db.free_cars()), random.choice(free), t)
            db.barrier("закрыт", t)
        elif busy:
            db.barrier("открыт", t)
            db.car_out(random.choice(busy), t)
            db.barrier("закрыт", t)

if __name__ == "__main__":
    fill()
    print("База заполнена")
    print("Свободно:", db.count_free())
    print("Занято:", db.count_busy())
    print("Открытий шлагбаума:", db.count_opens())