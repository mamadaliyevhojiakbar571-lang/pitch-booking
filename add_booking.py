import sqlite3

connection = sqlite3.connect("pitch_booking.db")
connection.execute("PRAGMA foreign_keys = ON")

customer_id = 3
pitch_id = 1
new_start_time = '2026-11-30 21:00'
new_end_time = '2026-11-30 22:00'

if new_start_time >= new_end_time:
    print("Xatolik: Tugash vaqti boshlanish vaqtidan keyinroq bo'lishi kerak!")
else:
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
        try:
            connection.execute(
                """
                INSERT INTO bookings(customer_id, pitch_id, start_time, end_time, status)
                VALUES(?, ?, ?, ?, ?)
                """,
                (customer_id, pitch_id, new_start_time, new_end_time, 'pending')
            )
            connection.commit()
            print(f"{new_start_time} - {new_end_time} vaqt oralig'iga joy muvaffaqiyatli band qilindi!")
        except sqlite3.IntegrityError:
            print("Xatolik: Bunday foydalanuvchi yoki maydon bazada mavjud emas!")

connection.close()

