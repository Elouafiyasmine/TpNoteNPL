def agent_callback(event, **kwargs):
    if event.type == "agent_start":
        print(f"[AGENT START] {event.agent_name}")
    elif event.type == "agent_end":
        print(f"[AGENT END] {event.agent_name}")
