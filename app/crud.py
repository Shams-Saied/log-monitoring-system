from app.database import cursor, conn

def insert_log(log):
    cursor.execute(
        "INSERT INTO logs (level, message, service, timestamp) VALUES (?, ?, ?, ?)",
        (log.level, log.message, log.service, log.timestamp)
    )
    conn.commit()
    return cursor.lastrowid


def fetch_logs():
    cursor.execute("SELECT * FROM logs")
    rows = cursor.fetchall()

    logs = []
    for row in rows:
        logs.append({
            "id": row[0],
            "level": row[1],
            "message": row[2],
            "service": row[3],
            "timestamp": row[4]
        })

    return logs