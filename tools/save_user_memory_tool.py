from memory.user_memory_service import load_user_memory, save_user_memory

def save_user_memory_tool(user_id: str, patient_data: dict) -> dict:
    # ignore appels invalides
    if not isinstance(patient_data, dict) or "nom" not in patient_data:
        return {"status": "ignored", "reason": "invalid patient_data"}

    # ignore doublons (si déjà pareil)
    current = load_user_memory(user_id)
    if current == patient_data:
        return {"status": "ok", "dedup": True}

    save_user_memory(user_id, patient_data)
    return {"status": "ok", "saved_for": user_id}
