import sqlite3
from fastapi import FastAPI, HTTPException
from datetime import datetime
from pydantic import BaseModel

from add_booking import new_start_time, new_end_time


class BookingCreate(BaseModel):
    customer_id: int
    pitch_id: int
    start_time: datetime
    end_time: datetime


app = FastAPI()


@app.get("/pitches")
def get_pitches():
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
    connection = sqlite3.connect("pitch_booking.db")
    connection.execute("PRAGMA foreign_keys = ON")
    new_start_time = booking.start_time.strftime("%Y-%m-%d %H:%M")
    new_end_time = booking.end_time.strftime("%Y-%m-%d %H:%M")
    cursor = connection.execute(
        """
        SELECT start_time, end_time
        FROM bookings
        WHERE pitch_id = ?
          AND ? < end_time
          AND ? > start_time
        """,
        (booking.pitch_id, new_start_time, new_end_time)
    )
    conflicts = cursor.fetchall()
    if conflicts:
        busy_slots = []
        for start_time, end_time in conflicts:
            busy_slots.append({"start_time": start_time, "end_time": end_time})
        connection.close()
        raise HTTPException(status_code=409, detail={"message": "Bu vaqtda maydon band", "busy_slots": busy_slots})

    try:
        connection.execute(
            """
            INSERT INTO bookings(customer_id, pitch_id, start_time, end_time, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            (booking.customer_id, booking.pitch_id, new_start_time, new_end_time, 'pending')
        )
        connection.commit()
    except sqlite3.IntegrityError:
        connection.close()
        raise HTTPException(status_code=404, detail="Bunday foydalanuvchi yoki maydon bazada mavjud emas!")
    connection.close()
    return booking
