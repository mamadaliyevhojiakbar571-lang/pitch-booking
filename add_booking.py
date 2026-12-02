import sqlite3
connection = sqlite3.connect("pitch_booking.db")
connection.execute("PRAGMA foreign_keys = ON")
pitch_id = 1
new_start_time = '2026-11-30 18:30'
new_end_time = '2026-11-30 19:30'
cursor = connection.execute( """ 
        SELECT * FROM bookings 
        WHERE pitch_id = ? 
        AND ? < end_time 
        AND  ? > start_time 
        """,
         (pitch_id , new_start_time, new_end_time )

    )

conflicts = cursor.fetchall()

print(conflicts)
connection.close()

