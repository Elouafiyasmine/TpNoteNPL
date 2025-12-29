from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from tools.planning_tool import propose_slots_tool
from tools.date_tool import resolve_date_tool

from clinic_agent.callbacks.log_callbacks import (
    before_agent, after_agent,
    before_model, after_model,
    before_tool, after_tool
)

agent_rdv = LlmAgent(
    name="agent_rdv",
    model=LiteLlm(model="ollama_chat/qwen2.5:7b"),
    tools=[resolve_date_tool, propose_slots_tool],
    instruction=(
        "Réponds UNIQUEMENT en français.\n"
        "But: proposer des créneaux de rendez-vous.\n"
        "1) Si l'utilisateur donne 'demain' ou une date, appelle resolve_date_tool(text).\n"
        "2) Si resolve_date_tool renvoie status=ok, appelle propose_slots_tool(date).\n"
        "3) Propose 3 créneaux max et demande lequel il choisit.\n"
        "Ne demande JAMAIS l'email."
    ),
    before_agent_callback=before_agent,
    after_agent_callback=after_agent,
    before_model_callback=before_model,
    after_model_callback=after_model,
    before_tool_callback=before_tool,
    after_tool_callback=after_tool,
)
