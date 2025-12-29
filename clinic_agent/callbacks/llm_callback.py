def llm_callback(event, **kwargs):
    if event.type == "llm_end":
        usage = event.response.get("usage", {})
        print(
            f"[LLM] model={event.model} "
            f"tokens={usage.get('total_tokens')}"
        )
