import sqlite3
from fastapi import FastAPI, HTTPException
from datetime import datetime
from pydantic import BaseModel


class BookingCreate(BaseModel):
    customer_id: int
    pitch_id: int
    start_time: datetime
    end_time: datetime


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


@app.post("/bookings", status_code=201)
def add_booking(booking: BookingCreate):
    if booking.start_time >= booking.end_time:
        raise HTTPException(status_code=422, detail="Tugash vaqti boshlanish vaqtidan keyin bo'lishi kerak")
    return booking
