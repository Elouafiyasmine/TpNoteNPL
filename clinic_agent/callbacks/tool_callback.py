def tool_callback(event, **kwargs):
    if event.type == "tool_start":
        print(
            f"[TOOL CALL] {event.tool_name} "
            f"args={event.args}"
        )
