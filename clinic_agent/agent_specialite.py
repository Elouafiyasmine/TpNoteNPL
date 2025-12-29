from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from memory.app_memory import SPECIALITES_MEDICALES

from clinic_agent.callbacks.log_callbacks import (
    before_agent, after_agent,
    before_model, after_model,
    before_tool, after_tool
)

agent_specialite = LlmAgent(
    name="agent_specialite",
    model=LiteLlm(model="ollama_chat/qwen2.5:7b"),
    instruction=(
        "Réponds UNIQUEMENT en français.\n"
        f"Spécialités disponibles: {SPECIALITES_MEDICALES}.\n"
        "Objectif: identifier la spécialité demandée.\n"
        "Réponds par: '✅ Spécialité choisie: <specialité>'.\n"
        "Ne demande JAMAIS l'email."
    ),
    before_agent_callback=before_agent,
    after_agent_callback=after_agent,
    before_model_callback=before_model,
    after_model_callback=after_model,
    before_tool_callback=before_tool,
    after_tool_callback=after_tool,
)
