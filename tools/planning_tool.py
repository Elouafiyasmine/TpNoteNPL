from datetime import datetime, timedelta

def propose_slots_tool(date: str, start: str = "09:00", end: str = "17:00", step_minutes: int = 30) -> dict:
    """
    Propose des créneaux simples.
    date: 'YYYY-MM-DD'
    """
    d = datetime.strptime(date, "%Y-%m-%d")
    h1 = datetime.strptime(start, "%H:%M").time()
    h2 = datetime.strptime(end, "%H:%M").time()

    cur = datetime.combine(d.date(), h1)
    stop = datetime.combine(d.date(), h2)

    slots = []
    while cur < stop:
        slots.append(cur.strftime("%H:%M"))
        cur += timedelta(minutes=step_minutes)

    return {"status": "ok", "date": date, "slots": slots[:8]}  # on limite à 8
