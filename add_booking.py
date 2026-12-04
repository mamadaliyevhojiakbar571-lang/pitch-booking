import sqlite3

connection = sqlite3.connect("pitch_booking.db")
connection.execute("PRAGMA foreign_keys = ON")

customer_id = 3
pitch_id = 1
new_start_time = '2026-11-30 19:00'
new_end_time = '2026-11-30 20:00'

cursor = connection.execute(
    """
    SELECT start_time, end_time FROM bookings
    WHERE pitch_id = ?
      AND ? < end_time
      AND ? > start_time
    """,
    (pitch_id, new_start_time, new_end_time)
)

conflicts = cursor.fetchall()

if conflicts:
    for start_time, end_time in conflicts:
        print(f"{start_time} - {end_time} vaqt oraliqlariga joy band qilingan!")
else:
    connection.execute(
        """
        INSERT INTO bookings(customer_id, pitch_id, start_time, end_time, status)
        VALUES(?, ?, ?, ?, ?)
        """,
        (customer_id, pitch_id, new_start_time, new_end_time, 'pending')
    )
    connection.commit()
    print(f"{new_start_time} - {new_end_time} Vaqt oralig'iga joy muvaffaqiyatli band qilindi!")

connection.close()

