import sqlite3
from fastapi import FastAPI

app = FastAPI()


@app.get("/pitches")
def get_pitches():
    connection = sqlite3.connect("pitch_booking.db")
    cursor = connection.execute("SELECT id, name, location, price FROM pitches")

    rows = cursor.fetchall()
    connection.close()

    pitches = []

    for pitch_id, name, location, price in rows:
        pitches.append({"id": pitch_id, "name": name, "location": location, "price": price})

    return pitches
