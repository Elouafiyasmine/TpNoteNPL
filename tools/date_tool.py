from datetime import datetime, timedelta

def resolve_date_tool(text: str) -> dict:
    """
    Convertit 'demain', 'aujourd'hui', 'YYYY-MM-DD' -> date ISO.
    """
    t = text.strip().lower()
    today = datetime.now().date()

    if "demain" in t:
        d = today + timedelta(days=1)
        return {"status": "ok", "date": d.isoformat()}

    # si déjà au format ISO
    try:
        d = datetime.strptime(text.strip(), "%Y-%m-%d").date()
        return {"status": "ok", "date": d.isoformat()}
    except:
        return {"status": "error", "message": "Donne une date au format YYYY-MM-DD (ou 'demain')."}
